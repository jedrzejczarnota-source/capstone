"""
BridgeStep Career Partners — Requirement 6: LangSmith Monitoring Sample
Runs all 10 synthetic mobile-gaming JDs through the exact same evidence-grounded
CV tailoring prompt used in the n8n POC, with full LangSmith tracing enabled.

Outputs saved to `langsmith/`:
  1. langsmith_sample_results.csv  -> Per-JD latency, token counts, cost (cents), citations, gaps
  2. langsmith_sample_outputs.json -> Full structured AI outputs for coach inspection
  3. langsmith_summary.md          -> Executive observability report for Chleo + Req 7 cost inputs

Usage:
  python langsmith/run_langsmith_sample.py
"""

from __future__ import annotations

import csv
import json
import os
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

# ---------------------------------------------------------------------------
# Configuration & Paths
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent

# Resolve paths from the repository root so the script remains runnable even
# when launched from a different working directory.
_ROOT_CANDIDATES = (SCRIPT_DIR, SCRIPT_DIR.parent)
REPO_ROOT = next(
    (
        root
        for root in _ROOT_CANDIDATES
        if (root / ".env").exists()
        or (root / "data" / "synthetic_cv_archive.csv").exists()
        or (root / "synthetic_cv_archive.csv").exists()
    ),
    SCRIPT_DIR,
)
DATA_DIR = (
    REPO_ROOT / "data"
    if (REPO_ROOT / "data" / "synthetic_cv_archive.csv").exists()
    else REPO_ROOT
)

CV_ARCHIVE_PATH = DATA_DIR / "synthetic_cv_archive.csv"
JDS_PATH = DATA_DIR / "synthetic_jds.csv"

RESULTS_CSV_PATH = SCRIPT_DIR / "langsmith_sample_results.csv"
OUTPUTS_JSON_PATH = SCRIPT_DIR / "langsmith_sample_outputs.json"
SUMMARY_MD_PATH = SCRIPT_DIR / "langsmith_summary.md"

MODEL_NAME = "gpt-4o-mini"
TEMPERATURE = 0.2
MAX_TOKENS = 1200

# Published OpenAI API pricing for gpt-4o-mini (USD per 1M tokens)
# Source: https://openai.com/api/pricing/ (verified for Round 1 cost modeling)
INPUT_USD_PER_1M = 0.15
OUTPUT_USD_PER_1M = 0.60

SYSTEM_PROMPT = (
    "You are BridgeStep's Evidence-Grounded CV Tailoring Assistant for career coaches "
    "supporting mobile games professionals in Germany and Poland. STRICT TRANSPARENCY "
    "& ANTI-HALLUCINATION RULES:\n"
    "1. Use ONLY facts, metrics, employers, tools, and languages explicitly present in "
    "the VERIFIED CANDIDATE FACT ARCHIVE.\n"
    "2. NEVER invent, exaggerate, or infer unstated experience, tools, certifications, "
    "or languages.\n"
    "3. Every tailored bullet point and summary MUST cite its exact source tag(s) in "
    "the format [FACT_ID | SOURCE_CV_VERSION].\n"
    "4. If the Job Description asks for skills or experience missing from the archive, "
    "DO NOT fake them — list them transparently under identified_gaps so the career "
    "coach can address them honestly with the candidate.\n"
    "5. Output valid JSON only, matching the exact schema requested by the user."
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def load_environment() -> None:
    """Load .env from repo root (or cwd) and verify required API keys."""
    load_dotenv(REPO_ROOT / ".env")
    load_dotenv()

    # Ensure LangSmith tracing is explicitly active for this run
    os.environ.setdefault("LANGSMITH_TRACING", "true")
    os.environ.setdefault("LANGCHAIN_TRACING_V2", "true")
    os.environ.setdefault("LANGSMITH_PROJECT", "bridgestep-cv-tailoring-r1")

    missing = []
    if not os.getenv("OPENAI_API_KEY"):
        missing.append("OPENAI_API_KEY")
    if not os.getenv("LANGSMITH_API_KEY"):
        missing.append("LANGSMITH_API_KEY")

    if missing:
        print(
            "[ERROR] Missing required environment variable(s): "
            + ", ".join(missing)
            + "\nCreate a `.env` file in the repo root with:\n"
            "  OPENAI_API_KEY=sk-...\n"
            "  LANGSMITH_API_KEY=lsv2_...\n"
            "  LANGSMITH_TRACING=true\n"
            "  LANGSMITH_PROJECT=bridgestep-cv-tailoring-r1\n"
            "  # Uncomment the line below ONLY if your LangSmith account is in the EU region:\n"
            "  # LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com\n",
            file=sys.stderr,
        )
        sys.exit(1)


def load_csv_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        print(f"[ERROR] Required data file not found: {path}", file=sys.stderr)
        sys.exit(1)
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def build_user_prompt(jd: dict[str, str], facts: list[dict[str, str]]) -> str:
    candidate_name = facts[0].get("candidate_name", jd.get("candidate_id", "Candidate"))
    candidate_location = facts[0].get("candidate_location", "EU")

    formatted_facts = "\n".join(
        f"[{f['fact_id']} | {f['source_cv_version']}] "
        f"({f.get('section', '')} — {f.get('company_or_context', '')}, {f.get('timeframe', '')}): "
        f"{f['verified_fact_text']}"
        for f in facts
    )

    return (
        f"TARGET ROLE: {jd.get('role_title', '')}\n"
        f"TARGET COMPANY: {jd.get('company_name', '')}\n"
        f"LOCATION: {jd.get('location_type', '')} ({jd.get('target_country', '')})\n"
        f"STUDIO SEGMENT: {jd.get('studio_segment', '')}\n\n"
        f"JOB DESCRIPTION:\n{jd.get('job_description', '')}\n\n"
        f"---\n"
        f"VERIFIED CANDIDATE FACT ARCHIVE (Candidate: {candidate_name}, {candidate_location}):\n"
        f"{formatted_facts}\n\n"
        f"---\n"
        f"INSTRUCTIONS:\n"
        f"Return ONLY valid JSON with these exact keys:\n"
        f"{{\n"
        f'  "tailored_summary": "2-3 sentence executive summary grounded ONLY in the verified facts above, ending with fact citations like [LM-01 | CV-LM-04_Leadership].",\n'
        f'  "tailored_bullets": [\n'
        f'    "6-8 high-impact CV bullet points tailored to the JD, each ending with its exact citation [FACT_ID | SOURCE_CV_VERSION]."\n'
        f"  ],\n"
        f'  "matched_skills": ["List of skills explicitly supported by the verified facts"],\n'
        f'  "evidence_citations": ["Deduplicated list of cited [FACT_ID | SOURCE_CV_VERSION] tags used"],\n'
        f'  "identified_gaps": [\n'
        f'    "Explicit list of JD requirements NOT supported by the verified facts (do NOT invent or embellish experience to cover these)"\n'
        f"  ],\n"
        f'  "grounding_check": "Short note confirming zero unverified claims were added."\n'
        f"}}"
    )


def extract_token_usage(response: Any) -> tuple[int, int, int]:
    """Extract (input_tokens, output_tokens, total_tokens) across langchain-openai versions."""
    usage = getattr(response, "usage_metadata", None) or {}
    in_tok = usage.get("input_tokens")
    out_tok = usage.get("output_tokens")
    tot_tok = usage.get("total_tokens")

    if in_tok is None or out_tok is None:
        meta_usage = (getattr(response, "response_metadata", None) or {}).get("token_usage", {})
        in_tok = meta_usage.get("prompt_tokens", 0)
        out_tok = meta_usage.get("completion_tokens", 0)
        tot_tok = meta_usage.get("total_tokens", in_tok + out_tok)

    return int(in_tok or 0), int(out_tok or 0), int(tot_tok or (int(in_tok or 0) + int(out_tok or 0)))


def parse_json_safe(raw_text: str) -> tuple[dict[str, Any] | None, bool]:
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[-1]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        cleaned = cleaned.strip()
    try:
        parsed = json.loads(cleaned)
        return (parsed if isinstance(parsed, dict) else None), isinstance(parsed, dict)
    except json.JSONDecodeError:
        return None, False


# ---------------------------------------------------------------------------
# Traced Pipeline Function (1 Root LangSmith Trace per JD)
# ---------------------------------------------------------------------------
@traceable(
    name="bridgestep_evidence_grounded_cv_tailoring",
    run_type="chain",
    tags=["round1", "bridgestep", "use-case-1", "synthetic-data"],
)
def run_single_jd(
    llm: ChatOpenAI,
    jd: dict[str, str],
    candidate_facts: list[dict[str, str]],
) -> dict[str, Any]:
    """Execute one JD tailoring call with full input/output visibility in LangSmith."""
    user_prompt = build_user_prompt(jd, candidate_facts)

    start = time.perf_counter()
    response = llm.invoke(
        [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=user_prompt),
        ],
        config={
            "metadata": {
                "jd_id": jd.get("jd_id"),
                "candidate_id": jd.get("candidate_id"),
                "company_name": jd.get("company_name"),
                "role_title": jd.get("role_title"),
                "target_country": jd.get("target_country"),
                "retrieved_fact_count": len(candidate_facts),
            },
            "tags": [jd.get("jd_id", "unknown-jd"), jd.get("candidate_id", "unknown-cand")],
        },
    )
    latency_sec = round(time.perf_counter() - start, 3)

    raw_content = response.content if isinstance(response.content, str) else json.dumps(response.content)
    parsed, json_valid = parse_json_safe(raw_content)

    in_tok, out_tok, tot_tok = extract_token_usage(response)
    cost_usd = (in_tok / 1_000_000) * INPUT_USD_PER_1M + (out_tok / 1_000_000) * OUTPUT_USD_PER_1M
    cost_cents = cost_usd * 100

    return {
        "jd_id": jd.get("jd_id", ""),
        "candidate_id": jd.get("candidate_id", ""),
        "candidate_name": candidate_facts[0].get("candidate_name", ""),
        "company_name": jd.get("company_name", ""),
        "role_title": jd.get("role_title", ""),
        "target_country": jd.get("target_country", ""),
        "retrieved_facts": len(candidate_facts),
        "latency_seconds": latency_sec,
        "input_tokens": in_tok,
        "output_tokens": out_tok,
        "total_tokens": tot_tok,
        "cost_usd": round(cost_usd, 6),
        "cost_cents": round(cost_cents, 4),
        "json_valid": json_valid,
        "bullets_count": len(parsed.get("tailored_bullets", [])) if parsed else 0,
        "citations_count": len(parsed.get("evidence_citations", [])) if parsed else 0,
        "gaps_flagged_count": len(parsed.get("identified_gaps", [])) if parsed else 0,
        "expected_gap_for_human_audit": jd.get("expected_gap_for_eval", ""),
        "identified_gaps": parsed.get("identified_gaps", []) if parsed else [],
        "parsed_output": parsed,
        "raw_output": None if json_valid else raw_content,
    }


# ---------------------------------------------------------------------------
# Report Writers
# ---------------------------------------------------------------------------
def write_outputs(results: list[dict[str, Any]], project_name: str) -> None:
    # 1. CSV summary (one row per JD)
    csv_fields = [
        "jd_id",
        "candidate_id",
        "candidate_name",
        "company_name",
        "role_title",
        "target_country",
        "retrieved_facts",
        "latency_seconds",
        "input_tokens",
        "output_tokens",
        "total_tokens",
        "cost_usd",
        "cost_cents",
        "json_valid",
        "bullets_count",
        "citations_count",
        "gaps_flagged_count",
        "expected_gap_for_human_audit",
        "identified_gaps_joined",
    ]
    with RESULTS_CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for r in results:
            row = {k: r.get(k, "") for k in csv_fields if k != "identified_gaps_joined"}
            row["identified_gaps_joined"] = " | ".join(r.get("identified_gaps", []))
            writer.writerow(row)

    # 2. Full JSON archive of outputs
    with OUTPUTS_JSON_PATH.open("w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # 3. Markdown observability summary for Chleo & Requirement 7 cost inputs
    latencies = [r["latency_seconds"] for r in results]
    costs_usd = [r["cost_usd"] for r in results]
    costs_cents = [r["cost_cents"] for r in results]
    total_tokens = [r["total_tokens"] for r in results]
    valid_count = sum(1 for r in results if r["json_valid"])

    avg_latency = statistics.mean(latencies) if latencies else 0.0
    avg_cost_cents = statistics.mean(costs_cents) if costs_cents else 0.0
    total_cost_cents = sum(costs_cents)
    avg_tokens = statistics.mean(total_tokens) if total_tokens else 0.0

    # Extrapolation for Requirement 7 (e.g., 60 coaches x 15 tailored CVs/month = 900 drafts/month)
    est_monthly_900_usd = (statistics.mean(costs_usd) * 900) if costs_usd else 0.0

    timestamp_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# LangSmith Observability Report — 10-Run Monitoring Sample (Requirement 6)",
        "",
        f"**Run Timestamp:** {timestamp_utc}  ",
        f"**LangSmith Project:** `{project_name}`  ",
        f"**Model:** `{MODEL_NAME}` (`temperature={TEMPERATURE}`, strict JSON mode)  ",
        "**Data Scope:** 100% synthetic mobile-gaming JDs (`data/synthetic_jds.csv`) & CV archives (`data/synthetic_cv_archive.csv`)",
        "",
        "---",
        "",
        "## 1. Executive Summary (Showing Chleo Every Second & Every Cent)",
        "",
        "| Metric | Measured Value (n = 10 Runs) |",
        "| :--- | :--- |",
        f"| **Successful Structured Outputs** | {valid_count} / {len(results)} ({(valid_count / max(len(results), 1)) * 100:.0f}%) |",
        f"| **Average Latency per Tailored CV** | **{avg_latency:.2f} s** (min {min(latencies):.2f} s / max {max(latencies):.2f} s) |",
        f"| **Average Tokens per Call** | **{avg_tokens:.0f} tokens** |",
        f"| **Average API Cost per Tailored CV** | **{avg_cost_cents:.4f}¢** (${statistics.mean(costs_usd):.6f}) |",
        f"| **Total Cost for All 10 Demo Runs** | **{total_cost_cents:.4f}¢** (${sum(costs_usd):.5f}) |",
        f"| **Projected API Spend @ 900 Drafts/Month** | **${est_monthly_900_usd:.2f} / month** *(input for Requirement 7)* |",
        "",
        "---",
        "",
        "## 2. Per-Run Trace Breakdown",
        "",
        "| JD ID | Candidate | Target Role & Studio | Latency (s) | Tokens | Cost (¢) | Citations | Gaps Flagged | Expected Gap (Human Audit Check) |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]

    for r in results:
        lines.append(
            f"| {r['jd_id']} | {r['candidate_id']} | {r['role_title']} @ {r['company_name']} | "
            f"{r['latency_seconds']:.2f} | {r['total_tokens']} | {r['cost_cents']:.4f} | "
            f"{r['citations_count']} | {r['gaps_flagged_count']} | {r['expected_gap_for_human_audit']} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 3. Why This Answers Chleo's \"Black Box\" Concern",
            "",
            "* **Full Traceability:** Every run above is logged in LangSmith with exact retrieved candidate facts, system guardrails, generated bullets, and `[FACT_ID | SOURCE_CV_VERSION]` tags.",
            "* **Predictable Unit Economics:** Measured token usage confirms AI API costs are fractions of a cent per tailored CV—meaning cost scales safely even during layoff waves.",
            "* **Human Audit, Not AI Self-Grading:** The `expected_gap_for_human_audit` column is deliberately withheld from the LLM prompt so a human consultant can verify whether the AI flagged unbacked JD requirements instead of hallucinating them.",
            "",
            "## 4. LangSmith Dashboard Screenshots",
            "",
            "*(Drop 1–2 screenshots from your LangSmith project into `langsmith/screenshots/` before submission)*",
            "",
            "* **10-Run Trace List (Latency & Cost):** `![LangSmith Trace List](screenshots/langsmith_runs.png)`",
            "* **Single Trace Drill-Down (Input Facts → Cited Output):** `![LangSmith Trace Detail](screenshots/langsmith_trace_detail.png)`",
        ]
    )

    SUMMARY_MD_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> None:
    load_environment()
    project_name = os.getenv("LANGSMITH_PROJECT", "bridgestep-cv-tailoring-r1")

    cv_rows = load_csv_rows(CV_ARCHIVE_PATH)
    jd_rows = load_csv_rows(JDS_PATH)

    # Index verified facts by candidate_id
    facts_by_candidate: dict[str, list[dict[str, str]]] = {}
    for row in cv_rows:
        cid = row.get("candidate_id", "").strip()
        if cid:
            facts_by_candidate.setdefault(cid, []).append(row)

    llm = ChatOpenAI(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        model_kwargs={"response_format": {"type": "json_object"}},
    )

    print(
        f"Running {len(jd_rows)} synthetic JDs with `{MODEL_NAME}` "
        f"(LangSmith project: `{project_name}`)...\n"
    )

    results: list[dict[str, Any]] = []
    for idx, jd in enumerate(jd_rows, start=1):
        jd_id = jd.get("jd_id", f"JD-{idx:02d}")
        cid = jd.get("candidate_id", "").strip()
        candidate_facts = facts_by_candidate.get(cid, [])

        if not candidate_facts:
            print(f"  [{idx:02d}/{len(jd_rows)}] {jd_id} — SKIPPED (no facts found for {cid})")
            continue

        try:
            res = run_single_jd(llm=llm, jd=jd, candidate_facts=candidate_facts)
            results.append(res)
            status = "OK" if res["json_valid"] else "JSON_ERR"
            print(
                f"  [{idx:02d}/{len(jd_rows)}] {jd_id} ({cid}) | {status} | "
                f"{res['latency_seconds']:.2f}s | {res['total_tokens']} tok | "
                f"{res['cost_cents']:.4f}¢ | citations={res['citations_count']} | "
                f"gaps={res['gaps_flagged_count']}"
            )
        except Exception as exc:
            print(f"  [{idx:02d}/{len(jd_rows)}] {jd_id} — FAILED: {exc}", file=sys.stderr)

    if not results:
        print("\n[ERROR] No runs succeeded. Check API keys, endpoint region, and CSV files.", file=sys.stderr)
        sys.exit(1)

    write_outputs(results, project_name)

    avg_lat = statistics.mean(r["latency_seconds"] for r in results)
    avg_cents = statistics.mean(r["cost_cents"] for r in results)
    print(
        f"\nDone! {len(results)} traces logged to LangSmith project `{project_name}`.\n"
        f"  Avg latency: {avg_lat:.2f}s | Avg cost: {avg_cents:.4f}¢ / tailored CV\n"
        f"  Saved:\n"
        f"    - {RESULTS_CSV_PATH.relative_to(REPO_ROOT)}\n"
        f"    - {OUTPUTS_JSON_PATH.relative_to(REPO_ROOT)}\n"
        f"    - {SUMMARY_MD_PATH.relative_to(REPO_ROOT)}"
    )


if __name__ == "__main__":
    main()
