"""
BridgeStep Career Partners — Round 2 Held-Out Evaluation (20 Unseen Synthetic JDs)
Runs the exact same MVP prompt and deterministic citation check on 20 held-out JDs,
logs all 20 traces to LangSmith, and writes a human-audit scorecard CSV + summary.

Usage:
    python mvp/eval_20.py
"""

from __future__ import annotations

import csv
import json
import os
import re
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langsmith import traceable

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
CV_ARCHIVE_PATH = REPO_ROOT / "data" / "synthetic_cv_archive.csv"
HELDOUT_JDS_PATH = REPO_ROOT / "data" / "heldout_test_jds_20.csv"

RESULTS_CSV_PATH = SCRIPT_DIR / "eval_20_results.csv"
SUMMARY_MD_PATH = SCRIPT_DIR / "eval_20_summary.md"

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


def load_env() -> None:
    load_dotenv(REPO_ROOT / ".env")
    load_dotenv()
    os.environ.setdefault("LANGSMITH_TRACING", "true")
    os.environ.setdefault("LANGCHAIN_TRACING_V2", "true")
    os.environ.setdefault("LANGSMITH_PROJECT", "bridgestep-cv-tailoring-r2-eval20")

    if not os.getenv("OPENAI_API_KEY") or not os.getenv("LANGSMITH_API_KEY"):
        print("[ERROR] Set OPENAI_API_KEY and LANGSMITH_API_KEY in .env first.", file=sys.stderr)
        sys.exit(1)


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        print(f"[ERROR] File not found: {path}", file=sys.stderr)
        sys.exit(1)
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def build_prompt(jd: dict[str, str], facts: list[dict[str, str]]) -> str:
    candidate_name = facts[0].get("candidate_name", jd["candidate_id"])
    candidate_location = facts[0].get("candidate_location", "EU")
    formatted = "\n".join(
        f"[{f['fact_id']} | {f['source_cv_version']}] "
        f"({f.get('section', '')} — {f.get('company_or_context', '')}, {f.get('timeframe', '')}): "
        f"{f['verified_fact_text']}"
        for f in facts
    )
    return (
        f"TARGET ROLE: {jd['role_title']}\n"
        f"TARGET COMPANY: {jd['company_name']}\n"
        f"TARGET COUNTRY: {jd['target_country']}\n\n"
        f"JOB DESCRIPTION:\n{jd['job_description']}\n\n"
        f"---\n"
        f"VERIFIED CANDIDATE FACT ARCHIVE (Candidate: {candidate_name}, {candidate_location}):\n"
        f"{formatted}\n\n"
        f"---\n"
        f"INSTRUCTIONS:\n"
        f"Return ONLY valid JSON with these exact keys:\n"
        f"{{\n"
        f'  "tailored_summary": "2-3 sentence executive summary grounded ONLY in verified facts above, ending with citations like [LM-01 | CV-LM-04_Leadership].",\n'
        f'  "tailored_bullets": ["6-8 high-impact CV bullet points tailored to the JD, each ending with [FACT_ID | SOURCE_CV_VERSION]."],\n'
        f'  "matched_skills": ["Skills explicitly supported by the verified facts"],\n'
        f'  "evidence_citations": ["Deduplicated list of cited [FACT_ID | SOURCE_CV_VERSION] tags used"],\n'
        f'  "language_alerts": ["ONLY non-negotiable language requirements in the JD NOT met by the candidate\'s verified Languages fact (return [] if all met)."],\n'
        f'  "identified_gaps": ["ONLY concrete non-language JD requirements missing from ALL verified facts. Never flag a covered numeric threshold."],\n'
        f'  "grounding_check": "Short note confirming zero unverified claims were added."\n'
        f"}}"
    )


@traceable(
    name="bridgestep_r2_heldout_eval",
    run_type="chain",
    tags=["round2", "heldout-20", "bridgestep"],
)
def run_one(llm: ChatOpenAI, jd: dict[str, str], facts: list[dict[str, str]]) -> dict[str, Any]:
    prompt = build_prompt(jd, facts)
    start = time.perf_counter()
    resp = llm.invoke(
        [SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=prompt)],
        config={"metadata": {"jd_id": jd["jd_id"], "candidate_id": jd["candidate_id"]}},
    )
    latency = round(time.perf_counter() - start, 2)
    raw = resp.content if isinstance(resp.content, str) else json.dumps(resp.content)

    try:
        parsed = json.loads(raw)
        json_valid = isinstance(parsed, dict)
    except json.JSONDecodeError:
        parsed, json_valid = {}, False

    usage = getattr(resp, "usage_metadata", None) or {}
    in_tok = int(usage.get("input_tokens") or 0)
    out_tok = int(usage.get("output_tokens") or 0)
    tot_tok = int(usage.get("total_tokens") or (in_tok + out_tok))
    cost_cents = ((in_tok / 1_000_000) * INPUT_USD_PER_1M + (out_tok / 1_000_000) * OUTPUT_USD_PER_1M) * 100

    valid_ids = {f["fact_id"] for f in facts}
    combined = "\n".join(
        [str(parsed.get("tailored_summary", ""))]
        + [str(b) for b in parsed.get("tailored_bullets", [])]
    )
    cited_ids = re.findall(r"\[([A-Z]{2,4}-\d{2})\s*\|", combined)
    invalid_ids = sorted({cid for cid in cited_ids if cid not in valid_ids})

    return {
        "jd_id": jd["jd_id"],
        "candidate_id": jd["candidate_id"],
        "role_title": jd["role_title"],
        "latency_s": latency,
        "tokens": tot_tok,
        "cost_cents": round(cost_cents, 4),
        "json_valid": json_valid,
        "citation_check_pass": len(invalid_ids) == 0 and len(cited_ids) > 0,
        "expected_gap_for_eval": jd.get("expected_gap_for_eval", ""),
        "ai_identified_gaps": " | ".join(parsed.get("identified_gaps", [])),
        "expected_language_alert": jd.get("expected_language_alert", ""),
        "ai_language_alerts": " | ".join(parsed.get("language_alerts", [])),
        # Blank columns for manual human audit (never let an LLM grade itself)
        "human_expected_gap_found_Y_N": "",
        "human_false_gaps_count": "",
        "human_fabricated_claims_count": "",
    }


def main() -> None:
    load_env()
    cv_rows = load_csv(CV_ARCHIVE_PATH)
    jd_rows = load_csv(HELDOUT_JDS_PATH)

    facts_by_cand: dict[str, list[dict[str, str]]] = {}
    for row in cv_rows:
        facts_by_cand.setdefault(row["candidate_id"].strip(), []).append(row)

    llm = ChatOpenAI(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        timeout=45,
        model_kwargs={"response_format": {"type": "json_object"}},
    )

    print(f"Running {len(jd_rows)} held-out synthetic JDs (LangSmith: {os.getenv('LANGSMITH_PROJECT')})...\n")
    results: list[dict[str, Any]] = []
    for idx, jd in enumerate(jd_rows, start=1):
        facts = facts_by_cand.get(jd["candidate_id"].strip(), [])
        res = run_one(llm, jd, facts)
        results.append(res)
        print(
            f"  [{idx:02d}/{len(jd_rows)}] {res['jd_id']} ({res['candidate_id']}) | "
            f"{res['latency_s']:.2f}s | {res['cost_cents']:.4f}c | "
            f"cite_pass={res['citation_check_pass']} | "
            f"gaps={res['ai_identified_gaps'] or 'None'} | lang={res['ai_language_alerts'] or 'None'}"
        )

    # Save CSV scorecard for human audit
    with RESULTS_CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    avg_lat = statistics.mean(r["latency_s"] for r in results)
    avg_cents = statistics.mean(r["cost_cents"] for r in results)
    cite_pass = sum(1 for r in results if r["citation_check_pass"])
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    md = "\n".join(
        [
            "# Round 2 Held-Out Evaluation Summary (20 Unseen Synthetic JDs)",
            "",
            f"**Run Timestamp:** {ts}  ",
            f"**Model:** `{MODEL_NAME}` (`temperature={TEMPERATURE}`)  ",
            f"**LangSmith Project:** `{os.getenv('LANGSMITH_PROJECT')}`",
            "",
            "## Automated Operational Metrics (n = 20)",
            f"- **Valid JSON Outputs:** {sum(1 for r in results if r['json_valid'])} / {len(results)}",
            f"- **Deterministic Citation Integrity Pass:** {cite_pass} / {len(results)}",
            f"- **Average Latency:** {avg_lat:.2f} s",
            f"- **Average API Cost:** {avg_cents:.4f} US cents / CV",
            "",
            "## Human Audit Instructions",
            "Open `mvp/eval_20_results.csv` and fill in the three human-audit columns (`human_expected_gap_found_Y_N`, `human_false_gaps_count`, `human_fabricated_claims_count`), then record the final totals in `mvp/mvp_documentation.md`.",
        ]
    )
    SUMMARY_MD_PATH.write_text(md + "\n", encoding="utf-8")
    print(f"\nDone! Saved:\n  - {RESULTS_CSV_PATH.relative_to(REPO_ROOT)}\n  - {SUMMARY_MD_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()