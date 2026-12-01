# Capstone Project — AI Consulting Package & Working MVP for BridgeStep Career Partners

**Client Scenario:** *BridgeStep Career Partners* (fictional benchmark) — a medium-sized (~110-employee) Outplacement & Career Coaching agency supporting displaced mobile games professionals across **Germany and Poland** (Berlin & Warsaw; 40 coaches in the games practice).  
**Executive Stakeholder:** Chleo (CEO) — skeptical of AI, concerned that AI is an untrustworthy "black box."  
**Target Use Case:** **Evidence-Grounded CV Tailoring Assistant ("Glass-Box RAG" -> `.docx`)** — retrieves strictly from a candidate's verified prior CV archive to draft role-specific CVs with inline `[FACT_ID | SOURCE_CV_VERSION]` citations, cross-border language alerts, and honest skill-gap flags for mandatory human-in-the-loop coach review.  
**Data & Compliance Notice:** **100% public research benchmarks and synthetic data only.** Zero real client records or real personal data are stored or processed in this repository. All regulatory documents reflect a **Compliance-Prepared** pre-deployment posture pending formal DPO sign-off before Pilot Week 3.

---

## Executive Summary

| Dimension | Key Finding / Deliverable Evidence |
| :--- | :--- |
| **Business Bottleneck (Synthetic Model)** | Across 90 modeled DE/PL mobile-gaming applications (`data/mobile_games_outplacement_synthetic.csv`), manual coach tailoring illustrates a **37.0%** interview rate vs. **10.0%** for generic CVs—but takes **85 min / 4.6 days** per application. Unverified generic AI cuts time to ~20 min but illustrates factual errors in **47.8%** of drafts. |
| **Hardened No-Code POC (`poc/`)** | Loop-free 8-node **n8n + Google Sheets** workflow (`poc/poc_workflow.json`) with strict per-candidate isolation, programmatic citation ID verification, anti-false-gap rules, `language_alerts`, and graceful error handling. |
| **Working MVP (`mvp/`)** | Self-contained **Python + Streamlit + LangChain** app (`mvp/app.py`) featuring side-by-side bullet-to-source verification, red cross-border language banners, mandatory Human-in-the-Loop sign-off, editable **`.docx`** export, and a **20-JD held-out evaluation** (`mvp/eval_20.py`). |
| **Measured Observability & Human Audit (LangSmith)** | **Round 1 (n=10):** **8.79 s** avg latency, **0.0631¢** avg cost/CV.<br>**Round 2 Held-Out Eval (n=20):** **20/20** valid JSON, **20/20** deterministic citation pass, **9.72 s** avg latency, **0.0617¢ ($0.000617)** avg cost/CV; human audit caught **19/20 (95.0%)** expected gaps and language alerts (**6/6** language blockers), with **0** false gaps and **0** fabricated claims (`bridgestep-cv-tailoring-r1`). |
| **Financial Business Case (`roi_risk_assessment.md`)** | **€26,000** total upfront CapEx (€18k ring-fenced for Pilot + €8k conditional Rollout) + **€372/mo** production OpEx. **12-Month Base ROI: 698.9%** (**270.3%** conservative; **+5.8%** severe cash-only stress test); **36-Month Base ROI: 2,264.4%**; Break-even in **Month 5**. |
| **EU AI Act & GDPR Readiness (`compliance/`)** | Strictly **candidate-side** assistive drafting (excluded from EU AI Act Annex III Point 4(a) High-Risk recruitment AI); aligned with active **Art. 50** transparency (Aug 2026) and voluntary **Art. 4** coach literacy; GDPR architecture built on **EU Frankfurt PostgreSQL/`pgvector`**, **OpenAI EU Data Residency + Zero Data Retention**, and **LangSmith EU**. |

---

## Repository Structure (Round 1 + Round 2)

```text
capstone/
├── README.md                                     # Unified Round 1 + Round 2 project overview
├── requirements.txt                              # Python dependencies (Streamlit, LangChain, docx)
├── .env.example                                  # Environment variable template (no real secrets)
├── use_case_definition.md                        # Round 2: Locked scope, KPIs & red lines
├── roi_risk_assessment.md                        # Round 2: 12/36-mo ROI, sensitivity & 8-risk matrix
├── strategic_plan.md                             # Round 2: 14-week roadmap, Go/No-Go gates & GTM
├── feedback/
│   └── round1_decision.md                        # Round 1 instructor review & formal KEEP decision
├── poc/                                          # Round 2: Hardened No-Code POC
│   ├── poc_workflow.json                         # Loop-free 8-node n8n workflow (v3 hardened)
│   └── poc_documentation.md                      # Architecture and production limits
├── mvp/                                          # Round 2: Working Python/Streamlit MVP
│   ├── app.py                                    # Single-file Streamlit app + .docx export
│   ├── eval_20.py                                # 20-JD held-out LangSmith evaluation script
│   ├── eval_20_results.csv                       # 20-JD human-audit scorecard
│   ├── eval_20_summary.md                        # 20-JD telemetry and human-audit summary
│   └── mvp_documentation.md                      # Setup, architecture, error handling & eval results
├── compliance/                                   # Round 2: Regulatory Readiness Pack
│   ├── eu_ai_act_compliance.md                   # Classification, Conformity Summary & Annex IV ToC
│   └── gdpr_documentation.md                     # Data flow map, RoPA, short DPIA, Rights & Transfers
├── data/                                         # Synthetic datasets (Round 1 + Round 2)
│   ├── mobile_games_outplacement_synthetic.csv   # 90-row synthetic Tableau dataset
│   ├── synthetic_cv_archive.csv                  # 46 verified facts across 3 fictional candidates
│   ├── synthetic_jds.csv                         # 10 synthetic JDs (Round 1 POC & LangSmith)
│   ├── heldout_test_jds_20.csv                   # 20 unseen held-out JDs (Round 2 MVP evaluation)
│   └── data_documentation.md                     # Schema & synthetic benchmark calibration notes
├── research/                                     # Round 1: Sector research, risks & 3 use cases
├── dashboard/                                    # Round 1: Tableau workbook, screenshot & docs
├── n8n/                                          # Round 1: Initial 6-node POC archive
├── langsmith/                                    # Round 1: 10-run monitoring script & summary
└── cost_estimation/                              # Round 1: Initial cost & timeline estimates
```

---

## Quickstart: Running the Working MVP & Evaluation

### 1. Install Dependencies & Configure Environment
```bash
# From the repository root (with your virtual/conda environment active)
python -m pip install -r requirements.txt

# Copy environment template and add your local keys (NEVER commit .env)
cp .env.example .env
# Edit .env to set OPENAI_API_KEY and LANGSMITH_API_KEY
```

### 2. Launch the Streamlit MVP
```bash
streamlit run mvp/app.py
```
1. Select a synthetic candidate (`CAND-01`, `CAND-02`, or `CAND-03`) and a sample JD in the sidebar (or paste custom facts/JD).
2. Click **Generate Evidence-Grounded CV Draft** to view live latency/cost metrics, cross-border **Language Alerts**, the **Side-by-Side Source Verification Table**, and **Identified Gaps**.
3. Tick the **Human-in-the-Loop Sign-Off** checkbox to unlock and download the formatted **`.docx`** CV.

### 3. Run the 20-JD Held-Out Evaluation (LangSmith Traced)
```bash
python mvp/eval_20.py
```
Logs all 20 unseen synthetic JDs to LangSmith (`bridgestep-cv-tailoring-r1`) and outputs `mvp/eval_20_results.csv`, which records automated telemetry alongside the human-audit fields for *Expected Gaps Found*, *False Gaps Raised*, and *Fabricated Claims*.

---

## Round 2 Deliverables Checklist

- [x] `feedback/round1_decision.md` — Round 1 instructor review & formal `KEEP` decision
- [x] `use_case_definition.md` — Tightened Use Case 1 scope, measurable KPIs & out-of-scope red lines
- [x] `poc/poc_workflow.json` + `poc/poc_documentation.md` — Hardened loop-free n8n POC
- [x] `mvp/app.py` + `mvp/eval_20.py` + `mvp/mvp_documentation.md` — Working Streamlit `.docx` MVP & human-audited 20-JD eval (**20/20** JSON and citation pass, **19/20** gaps caught, **0** false gaps, **0** fabrications)
- [x] `roi_risk_assessment.md` — 12/36-month ROI, break-even sensitivity & 8-risk 4-domain matrix
- [x] `compliance/eu_ai_act_compliance.md` — Classification, Conformity Assessment Summary & Annex IV ToC
- [x] `compliance/gdpr_documentation.md` — Data flow map, RoPA, short DPIA, Arts. 15–22 rights & transfers
- [x] `strategic_plan.md` — 14-week deployment roadmap, Go/No-Go gates, comms plan & GTM model
