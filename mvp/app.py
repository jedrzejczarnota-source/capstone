"""
BridgeStep Career Partners — Round 2 Working MVP
Single-file Streamlit application for Evidence-Grounded CV Tailoring.

Run locally:
    streamlit run mvp/app.py
"""

from __future__ import annotations

import io
import json
import os
import re
import time
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st
from docx import Document
from docx.shared import Pt
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langsmith import traceable

# ---------------------------------------------------------------------------
# Paths, Pricing & Prompt Guardrails
# ---------------------------------------------------------------------------
APP_DIR = Path(__file__).resolve().parent
REPO_ROOT = APP_DIR.parent
CV_ARCHIVE_PATH = REPO_ROOT / "data" / "synthetic_cv_archive.csv"
SAMPLE_JDS_PATH = REPO_ROOT / "data" / "synthetic_jds.csv"
HELDOUT_JDS_PATH = REPO_ROOT / "data" / "heldout_test_jds_20.csv"

MODEL_NAME = "gpt-4o-mini"
TEMPERATURE = 0.15
MAX_TOKENS = 1400
INPUT_USD_PER_1M = 0.15
OUTPUT_USD_PER_1M = 0.60

SYSTEM_PROMPT = (
    "You are BridgeStep's Evidence-Grounded CV Tailoring Assistant for career coaches "
    "supporting mobile games professionals across Germany and Poland.\n"
    "STRICT TRANSPARENCY, ANTI-HALLUCINATION & ANTI-FALSE-GAP RULES:\n"
    "1. EVIDENCE ONLY: Use ONLY facts, metrics, employers, tools, degrees, and languages "
    "explicitly present in the VERIFIED CANDIDATE FACT ARCHIVE.\n"
    "2. ZERO FABRICATION: Never invent, exaggerate, or infer unstated experience, tools, "
    "certifications, or language fluencies.\n"
    "3. INLINE CITATIONS: The summary and every tailored bullet point MUST end with exact "
    "source tag(s) in the format [FACT_ID | SOURCE_CV_VERSION].\n"
    "4. ANTI-FALSE-GAP RULE: Only list a JD requirement under identified_gaps if NO "
    "verified fact in the archive covers it. Explicitly verify numeric thresholds before "
    "flagging a gap (e.g., if the archive states 7 years of LiveOps experience and the JD "
    "asks for 5+ years, the requirement IS MET — do NOT list it as a gap).\n"
    "5. CROSS-BORDER LANGUAGE ALERTS: Check all language requirements in the JD against "
    "the candidate's verified Languages fact. Put any unmet language requirement (e.g., "
    "native German C2 or Polish fluency when absent) exclusively into language_alerts, "
    "not identified_gaps. Return [] if all language requirements are satisfied.\n"
    "6. OUTPUT FORMAT: Return valid JSON only matching the exact schema requested."
)


# ---------------------------------------------------------------------------
# Environment & Data Helpers
# ---------------------------------------------------------------------------
def init_environment() -> None:
    load_dotenv(REPO_ROOT / ".env")
    load_dotenv()
    os.environ.setdefault("LANGSMITH_TRACING", "true")
    os.environ.setdefault("LANGCHAIN_TRACING_V2", "true")
    os.environ.setdefault("LANGSMITH_PROJECT", "bridgestep-cv-tailoring-r2-mvp")


@st.cache_data
def load_csv(path: Path) -> pd.DataFrame | None:
    if not path.exists():
        return None
    return pd.read_csv(path, dtype=str).fillna("")


def build_user_prompt(
    role_title: str,
    company_name: str,
    target_country: str,
    job_description: str,
    candidate_name: str,
    candidate_location: str,
    facts: list[dict[str, str]],
) -> str:
    formatted_facts = "\n".join(
        f"[{f['fact_id']} | {f['source_cv_version']}] "
        f"({f.get('section', 'Experience')} — {f.get('company_or_context', '')}, {f.get('timeframe', '')}): "
        f"{f['verified_fact_text']}"
        for f in facts
    )
    return (
        f"TARGET ROLE: {role_title or 'Not specified'}\n"
        f"TARGET COMPANY: {company_name or 'Not specified'}\n"
        f"TARGET COUNTRY: {target_country or 'EU'}\n\n"
        f"JOB DESCRIPTION:\n{job_description}\n\n"
        f"---\n"
        f"VERIFIED CANDIDATE FACT ARCHIVE (Candidate: {candidate_name}, {candidate_location}):\n"
        f"{formatted_facts}\n\n"
        f"---\n"
        f"INSTRUCTIONS:\n"
        f"Return ONLY valid JSON with these exact keys:\n"
        f"{{\n"
        f'  "tailored_summary": "2-3 sentence executive summary grounded ONLY in verified facts above, ending with citations like [LM-01 | CV-LM-04_Leadership].",\n'
        f'  "tailored_bullets": [\n'
        f'    "6-8 high-impact CV bullet points tailored to the JD, each ending with its exact citation [FACT_ID | SOURCE_CV_VERSION]."\n'
        f"  ],\n"
        f'  "matched_skills": ["Skills explicitly supported by the verified facts"],\n'
        f'  "evidence_citations": ["Deduplicated list of cited [FACT_ID | SOURCE_CV_VERSION] tags used"],\n'
        f'  "language_alerts": [\n'
        f'    "ONLY non-negotiable language requirements in the JD NOT met by the candidate\'s verified Languages fact (return [] if all met)."\n'
        f"  ],\n"
        f'  "identified_gaps": [\n'
        f'    "ONLY concrete non-language JD requirements missing from ALL verified facts. Never flag a covered numeric threshold (e.g., 7 yrs meets 5+ yrs)."\n'
        f"  ],\n"
        f'  "grounding_check": "Short factual note confirming zero unverified claims were added."\n'
        f"}}"
    )


def extract_tokens(response: Any) -> tuple[int, int, int]:
    usage = getattr(response, "usage_metadata", None) or {}
    in_tok = usage.get("input_tokens")
    out_tok = usage.get("output_tokens")
    tot_tok = usage.get("total_tokens")
    if in_tok is None or out_tok is None:
        meta = (getattr(response, "response_metadata", None) or {}).get("token_usage", {})
        in_tok = meta.get("prompt_tokens", 0)
        out_tok = meta.get("completion_tokens", 0)
        tot_tok = meta.get("total_tokens", in_tok + out_tok)
    return int(in_tok or 0), int(out_tok or 0), int(tot_tok or (int(in_tok or 0) + int(out_tok or 0)))


def parse_json_safe(raw_text: str) -> dict[str, Any]:
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[-1]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        cleaned = cleaned.strip()
    parsed = json.loads(cleaned)
    if not isinstance(parsed, dict):
        raise ValueError("Model returned valid JSON, but not a JSON object.")
    return parsed


def verify_citations(parsed: dict[str, Any], valid_fact_ids: set[str]) -> tuple[list[str], list[str]]:
    """Deterministic check: ensure every cited [FACT_ID | ...] exists in this candidate's archive."""
    combined = "\n".join(
        [str(parsed.get("tailored_summary", ""))]
        + [str(b) for b in parsed.get("tailored_bullets", [])]
        + [str(c) for c in parsed.get("evidence_citations", [])]
    )
    cited_ids = re.findall(r"\[([A-Z]{2,4}-\d{2})\s*\|", combined)
    invalid = sorted({cid for cid in cited_ids if cid not in valid_fact_ids})
    return cited_ids, invalid


def build_docx_bytes(
    candidate_name: str,
    candidate_location: str,
    role_title: str,
    company_name: str,
    summary_text: str,
    bullets_text: str,
    skills_text: str,
    include_citations: bool,
) -> bytes:
    """Create a clean, editable Microsoft Word (.docx) CV draft."""
    doc = Document()

    def strip_tags(text: str) -> str:
        return text if include_citations else re.sub(r"\s*\[[^\]]+\|[^\]]+\]", "", text).strip()

    # Header
    title = doc.add_heading(candidate_name, level=0)
    title.runs[0].font.size = Pt(18)
    subtitle = doc.add_paragraph(f"{candidate_location}  |  Target Role: {role_title} @ {company_name}")
    subtitle.runs[0].italic = True

    # Summary
    doc.add_heading("Professional Summary", level=1)
    doc.add_paragraph(strip_tags(summary_text))

    # Experience Bullets
    doc.add_heading("Selected Experience & Achievements", level=1)
    for line in bullets_text.splitlines():
        clean_line = line.strip().lstrip("•-* ").strip()
        if clean_line:
            doc.add_paragraph(strip_tags(clean_line), style="List Bullet")

    # Skills
    if skills_text.strip():
        doc.add_heading("Matched Core Skills", level=1)
        doc.add_paragraph(skills_text.strip())

    # Footer notice
    footer = doc.add_paragraph(
        "Generated with BridgeStep Evidence-Grounded CV Assistant — Verified & approved by Career Coach."
    )
    footer.runs[0].italic = True
    footer.runs[0].font.size = Pt(8)

    buf = io.BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf.getvalue()


# ---------------------------------------------------------------------------
# Traced LLM Call
# ---------------------------------------------------------------------------
@traceable(
    name="bridgestep_mvp_cv_tailoring",
    run_type="chain",
    tags=["round2", "mvp", "streamlit", "bridgestep"],
)
def generate_tailored_cv(
    role_title: str,
    company_name: str,
    target_country: str,
    job_description: str,
    candidate_id: str,
    candidate_name: str,
    candidate_location: str,
    facts: list[dict[str, str]],
) -> dict[str, Any]:
    user_prompt = build_user_prompt(
        role_title=role_title,
        company_name=company_name,
        target_country=target_country,
        job_description=job_description,
        candidate_name=candidate_name,
        candidate_location=candidate_location,
        facts=facts,
    )
    llm = ChatOpenAI(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        timeout=45,
        model_kwargs={"response_format": {"type": "json_object"}},
    )
    start = time.perf_counter()
    response = llm.invoke(
        [SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=user_prompt)],
        config={"metadata": {"candidate_id": candidate_id, "role_title": role_title}},
    )
    latency_sec = round(time.perf_counter() - start, 2)
    raw = response.content if isinstance(response.content, str) else json.dumps(response.content)
    parsed = parse_json_safe(raw)

    in_tok, out_tok, tot_tok = extract_tokens(response)
    cost_usd = (in_tok / 1_000_000) * INPUT_USD_PER_1M + (out_tok / 1_000_000) * OUTPUT_USD_PER_1M
    valid_ids = {f["fact_id"] for f in facts}
    cited_ids, invalid_ids = verify_citations(parsed, valid_ids)

    return {
        "parsed": parsed,
        "latency_sec": latency_sec,
        "total_tokens": tot_tok,
        "cost_cents": round(cost_usd * 100, 4),
        "cited_count": len(cited_ids),
        "invalid_ids": invalid_ids,
    }


# ---------------------------------------------------------------------------
# Streamlit UI
# ---------------------------------------------------------------------------
def main() -> None:
    init_environment()
    st.set_page_config(page_title="BridgeStep CV Tailoring MVP", layout="wide")

    st.title("BridgeStep Career Partners — Evidence-Grounded CV Tailoring MVP")
    st.caption(
        "Candidate-side, human-in-the-loop drafting assistant (100% synthetic data). "
        "Every bullet cites a verified source fact; missing requirements are flagged honestly."
    )

    # Graceful check 1: API key present?
    if not os.getenv("OPENAI_API_KEY"):
        st.error(
            "Missing `OPENAI_API_KEY`. Copy `.env.example` to `.env` in the repository root, "
            "add your OpenAI key, and restart Streamlit."
        )
        st.stop()

    cv_df = load_csv(CV_ARCHIVE_PATH)
    sample_jds_df = load_csv(SAMPLE_JDS_PATH)
    heldout_jds_df = load_csv(HELDOUT_JDS_PATH)

    # Keep the original sample JDs and make the 20 held-out evaluation JDs
    # available in the same selector. Either file may be absent without
    # preventing the app from loading its remaining JD source.
    jd_frames = [
        frame
        for frame in (sample_jds_df, heldout_jds_df)
        if frame is not None and not frame.empty
    ]
    jds_df = pd.concat(jd_frames, ignore_index=True) if jd_frames else None

    if cv_df is None or cv_df.empty:
        st.error(f"Could not find synthetic CV archive at `{CV_ARCHIVE_PATH}`.")
        st.stop()

    # ---------------- Sidebar: Candidate & JD Selection ----------------
    with st.sidebar:
        st.header("1. Candidate Archive")
        input_mode = st.radio("Source", ["Synthetic Candidate (CSV)", "Paste Custom Facts"])

        if input_mode == "Synthetic Candidate (CSV)":
            cand_options = (
                cv_df[["candidate_id", "candidate_name", "candidate_location"]]
                .drop_duplicates()
                .to_dict("records")
            )
            selected_cand = st.selectbox(
                "Select Candidate",
                options=cand_options,
                format_func=lambda c: f"{c['candidate_id']} — {c['candidate_name']} ({c['candidate_location']})",
            )
            candidate_id = selected_cand["candidate_id"]
            candidate_name = selected_cand["candidate_name"]
            candidate_location = selected_cand["candidate_location"]
            facts = cv_df[cv_df["candidate_id"] == candidate_id].to_dict("records")
            st.success(f"Loaded **{len(facts)} verified facts** for {candidate_name}.")
        else:
            candidate_id = "CUSTOM"
            candidate_name = st.text_input("Candidate Name", value="Demo Candidate")
            candidate_location = st.text_input("Location", value="Berlin, Germany")
            custom_text = st.text_area(
                "Paste verified CV lines (1 fact per line)",
                height=180,
                placeholder="7 years managing F2P mobile LiveOps in Berlin...\nFluent English (C1), Native German (C2)...",
            )
            facts = [
                {
                    "fact_id": f"CU-{i:02d}",
                    "source_cv_version": "User_Paste",
                    "section": "Verified Fact",
                    "company_or_context": "Custom",
                    "timeframe": "",
                    "verified_fact_text": line.strip(),
                }
                for i, line in enumerate(custom_text.splitlines(), start=1)
                if line.strip()
            ]
            st.info(f"Parsed **{len(facts)} custom facts**.")

        st.divider()
        st.header("2. Target Job Description")
        jd_mode = st.radio("JD Input", ["Load Sample Synthetic JD", "Paste Custom JD"])

        default_role, default_company, default_country, default_jd = "", "", "Germany", ""
        if jd_mode == "Load Sample Synthetic JD" and jds_df is not None and not jds_df.empty:
            matching_jds = jds_df[jds_df["candidate_id"] == candidate_id]
            pool = matching_jds if not matching_jds.empty else jds_df
            jd_records = pool.to_dict("records")
            chosen_jd = st.selectbox(
                "Select Sample JD",
                options=jd_records,
                format_func=lambda r: f"{r['jd_id']} — {r['role_title']} @ {r['company_name']} ({r['target_country']})",
            )
            default_role = chosen_jd.get("role_title", "")
            default_company = chosen_jd.get("company_name", "")
            default_country = chosen_jd.get("target_country", "EU")
            default_jd = chosen_jd.get("job_description", "")

        role_title = st.text_input("Role Title", value=default_role)
        company_name = st.text_input("Studio / Company", value=default_company)
        target_country = st.text_input("Target Country", value=default_country)
        job_description = st.text_area("Job Description Text", value=default_jd, height=200)

        run_btn = st.button("Generate Grounded CV Draft", type="primary", use_container_width=True)

    # ---------------- Run Generation ----------------
    if run_btn:
        if not job_description.strip():
            st.warning("Please enter or select a Job Description before generating a draft.")
        elif not facts:
            st.warning("No verified CV facts found. Select a candidate or paste at least one fact.")
        else:
            with st.spinner("Retrieving verified facts and drafting grounded CV (traced in LangSmith)..."):
                try:
                    result = generate_tailored_cv(
                        role_title=role_title,
                        company_name=company_name,
                        target_country=target_country,
                        job_description=job_description,
                        candidate_id=candidate_id,
                        candidate_name=candidate_name,
                        candidate_location=candidate_location,
                        facts=facts,
                    )
                    st.session_state["last_result"] = result
                    st.session_state["last_meta"] = {
                        "candidate_name": candidate_name,
                        "candidate_location": candidate_location,
                        "role_title": role_title,
                        "company_name": company_name,
                        "facts_lookup": {f["fact_id"]: f for f in facts},
                    }
                except json.JSONDecodeError:
                    st.error("The AI returned malformed JSON. Please retry — no draft was saved.")
                except Exception as exc:
                    st.error(f"AI service error (check API key, quota, or internet connection): {exc}")

    # ---------------- Display Glass-Box Review Screen ----------------
    if "last_result" not in st.session_state:
        st.info("Select a candidate and Job Description in the left sidebar, then click **Generate Grounded CV Draft**.")
        return

    res = st.session_state["last_result"]
    meta = st.session_state["last_meta"]
    parsed = res["parsed"]
    facts_lookup: dict[str, dict[str, str]] = meta["facts_lookup"]

    # Top observability & integrity strip
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Latency", f"{res['latency_sec']:.2f} s")
    m2.metric("API Cost", f"{res['cost_cents']:.4f} ¢")
    m3.metric("Tokens Used", f"{res['total_tokens']}")
    integrity_label = "PASS" if not res["invalid_ids"] else f"FLAG ({len(res['invalid_ids'])})"
    m4.metric("Citation Check", integrity_label)

    if res["invalid_ids"]:
        st.error(
            f"Programmatic citation check flagged unrecognized ID(s): {', '.join(res['invalid_ids'])}. "
            "Do not approve without manual verification."
        )

    # Dedicated Cross-Border Language Alert Banner
    lang_alerts = [x for x in parsed.get("language_alerts", []) if str(x).strip()]
    if lang_alerts:
        st.error(
            "**CROSS-BORDER LANGUAGE ALERT (Cannot Be Patched Before Interview):**\n"
            + "\n".join(f"- {a}" for a in lang_alerts)
        )
    else:
        st.success("**Language Check:** No unmet language blockers detected for this role.")

    # Side-by-Side Source Verification Table (Speeds up Coach QA)
    st.subheader("1. Side-by-Side Source Verification (Glass-Box QA)")
    st.caption("Compare each drafted bullet directly against its verified source fact from the candidate's archive.")
    verification_rows = []
    for bullet in parsed.get("tailored_bullets", []):
        cited_ids = re.findall(r"\[([A-Z]{2,4}-\d{2})\s*\|", str(bullet))
        source_texts = []
        for cid in cited_ids:
            f = facts_lookup.get(cid)
            if f:
                source_texts.append(f"[{cid} | {f['source_cv_version']}] {f['verified_fact_text']}")
            else:
                source_texts.append(f"[{cid}] NOT FOUND IN ARCHIVE")
        verification_rows.append(
            {
                "Drafted CV Bullet": bullet,
                "Verified Source Fact(s)": " || ".join(source_texts) if source_texts else "No citation tag",
            }
        )
    st.dataframe(pd.DataFrame(verification_rows), use_container_width=True, hide_index=True)

    # Honest Gaps Panel
    gaps = [g for g in parsed.get("identified_gaps", []) if str(g).strip()]
    st.subheader("2. Identified Skill & Experience Gaps (Not Fabricated)")
    if gaps:
        for g in gaps:
            st.warning(f"- {g}")
    else:
        st.info("No unbacked non-language requirements identified.")

    # Coach Edit & Mandatory Human-in-the-Loop Export
    st.subheader("3. Coach Review & Word (.docx) Export")
    edited_summary = st.text_area("Professional Summary (Editable)", value=parsed.get("tailored_summary", ""), height=90)
    edited_bullets = st.text_area(
        "Tailored Bullets (Editable — one per line)",
        value="\n".join(f"• {b}" for b in parsed.get("tailored_bullets", [])),
        height=200,
    )
    edited_skills = st.text_input(
        "Matched Core Skills",
        value=", ".join(parsed.get("matched_skills", [])),
    )

    col_a, col_b = st.columns(2)
    with col_a:
        include_citations = st.checkbox("Keep [FACT_ID] citation tags in exported Word file", value=False)
    with col_b:
        coach_approved = st.checkbox(
            "Human-in-the-Loop Sign-Off: I have verified every claim against the candidate's archive.",
            value=False,
        )

    if coach_approved:
        docx_bytes = build_docx_bytes(
            candidate_name=meta["candidate_name"],
            candidate_location=meta["candidate_location"],
            role_title=meta["role_title"],
            company_name=meta["company_name"],
            summary_text=edited_summary,
            bullets_text=edited_bullets,
            skills_text=edited_skills,
            include_citations=include_citations,
        )
        safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", f"{meta['candidate_name']}_{meta['company_name']}")
        st.download_button(
            label="Download Approved CV (.docx)",
            data=docx_bytes,
            file_name=f"BridgeStep_Tailored_CV_{safe_name}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            type="primary",
        )
    else:
        st.info("Tick the **Human-in-the-Loop Sign-Off** box above to unlock `.docx` export.")


if __name__ == "__main__":
    main()
