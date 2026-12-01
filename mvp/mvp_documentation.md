# Working MVP Documentation — BridgeStep Evidence-Grounded CV Tailoring

**Application File:** `mvp/app.py` (Single-file Python + Streamlit application)  
**Held-Out Evaluation Script:** `mvp/eval_20.py` + `data/heldout_test_jds_20.csv`  
**Primary Capability:** Candidate-side, evidence-grounded CV tailoring with side-by-side citation verification, cross-border language alerts, human-in-the-loop sign-off, and editable Microsoft Word (`.docx`) export.  
**Data Notice:** 100% synthetic candidate archives and synthetic mobile-gaming job descriptions.

---

## 1. Architecture & Why We Kept It Simple

```text
[Streamlit UI: Candidate Selection + Target JD]
        │
        ▼
[Structured Retrieval: pandas filter on data/synthetic_cv_archive.csv]
        │  (100% recall per candidate; zero cross-candidate leakage)
        ▼
[OpenAI gpt-4o-mini (temp 0.15, strict JSON) + LangSmith Tracing]
        │
        ▼
[Deterministic Citation Check (Regex) + Side-by-Side QA Table + Language Alert Banner]
        │
        ▼
[Mandatory Coach HITL Checkbox] ──► [Formatted .docx Export (python-docx)]
```

### Key Architectural Decision: Structured Retrieval vs. Vector Database (MVP vs. Production)
* **Why structured retrieval in this MVP:** Each candidate's multi-CV archive contains 15–80 verified facts (~1,500–3,000 tokens), which fits comfortably inside one `gpt-4o-mini` context window with **100% recall**. Naive `top-k` vector search (e.g., Pinecone) risks omitting a candidate's `Languages` or tenure summary fact and triggering false gaps—and Pinecone's free Starter tier is US-hosted (`us-east-1`), which conflicts with EU GDPR residency goals.
* **Production Upgrade Path:** When scaling to thousands of multi-document candidates in Phase 3 (`strategic_plan.md`), BridgeStep migrates to **EU-hosted PostgreSQL + `pgvector` (Frankfurt)** using hybrid retrieval (deterministic injection of core profile/language facts + semantic ranking of project bullets).

---

## 2. How to Run Locally

```bash
# 1. Activate the project environment and install dependencies
conda activate bootcamp-env
python -m pip install -r requirements.txt

# 2. Configure API keys locally (never commit .env)
cp .env.example .env
# Add OPENAI_API_KEY and LANGSMITH_API_KEY inside .env

# 3. Launch the Streamlit MVP
python -m streamlit run mvp/app.py
```

### Running the 20-Case Held-Out Evaluation
```bash
python mvp/eval_20.py
```
This runs all 20 unseen synthetic JDs (`data/heldout_test_jds_20.csv`), logs 20 traces to LangSmith (`bridgestep-cv-tailoring-r1`), and exports `mvp/eval_20_results.csv` with automated telemetry and human-audit fields.

---

## 3. Error Handling & Safety Guardrails

| Failure Mode | Handled In `mvp/app.py` | User Experience |
| :--- | :--- | :--- |
| **Missing `OPENAI_API_KEY`** | Startup check via `os.getenv` | Clean error banner with `.env.example` instructions; app halts safely |
| **Empty Job Description or No Facts** | Input validation before LLM call | Friendly warning banner; zero wasted API tokens |
| **OpenAI Outage / Timeout / Bad Key** | `try/except` with 45s timeout | Clear red error message explaining next step; no raw Python traceback |
| **Malformed JSON Output** | `json.loads` inside `try/except` | Clean retry prompt; no broken UI state |
| **Unrecognized Citation ID** | Deterministic regex check against candidate's `fact_id` set | Red warning banner flagging the exact unrecognized ID(s) |
| **Unapproved Export** | Mandatory HITL checkbox | `.docx` download button stays locked until the coach confirms manual verification |

---

## 4. 20-Case Held-Out Evaluation Results (2026-12-01 — Human Audited)

* **Run Timestamp:** `2026-12-01 13:44 UTC`
* **Model & Settings:** `gpt-4o-mini` (`temperature=0.15`, strict JSON mode)
* **LangSmith Project:** `bridgestep-cv-tailoring-r1`
* **Scorecard File:** `mvp/eval_20_results.csv`

| Evaluation Metric | Target | Measured & Audited Result (`n = 20` Held-Out JDs) |
| :--- | :---: | :---: |
| **Valid Structured JSON Outputs** | 20 / 20 | **20 / 20 (100%)** |
| **Deterministic Citation Integrity Pass** | 20 / 20 | **20 / 20 (100%)** |
| **Average Latency per Tailored CV** | < 15 s | **9.72 s** |
| **Average API Cost per Tailored CV** | < 0.2¢ | **0.0617¢** ($0.000617) |
| **Expected Gaps & Language Alerts Found (Human Audit)** | >= 90% | **19 / 20 (95.0%)** *(13/14 skill gaps + 6/6 language alerts)* |
| **False Gaps Raised (Human Audit, incl. `HO-15` 7 yrs vs 5+ yrs)** | <= 5% (<= 1) | **0 / 20 (0.0%)** |
| **Unflagged Fabricated Claims (Human Audit)** | 0 | **0 / 20 (0.0%)** |

### Human Audit Notes on Notable Edge Cases

1. **HO-10 — Single missed gap, no hallucination:** Apple Arcade subscription-only title experience was not flagged, and manual trace review found no invented Apple Arcade or subscription-only experience.
2. **HO-06 — Language blocker caught:** Native German C2 was correctly surfaced alongside the VR/UE5 gaps.
3. **HO-03 — Conservative P&L interpretation:** P&L ownership was flagged because the archive documented revenue forecasting and net bookings, not full studio P&L ownership.
4. **HO-15 — Numeric threshold handled correctly:** Seven verified years of LiveOps experience satisfied the JD's five-year requirement; only the unmet native Polish C2 requirement was flagged.

*Note: Automated telemetry confirms 100% schema reliability and programmatic citation integrity. Human audit confirms 95.0% expected-gap and language-alert recall, with no false gaps or fabricated claims.*
