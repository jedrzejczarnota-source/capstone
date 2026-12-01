# Capstone Round 1 — AI Consulting Pitch for BridgeStep Career Partners

**Client Scenario:** *BridgeStep Career Partners* (fictional benchmark) — a medium-sized (~110-employee) Outplacement & Career Coaching agency supporting displaced mobile games professionals across **Germany and Poland** (Berlin & Warsaw offices).  
**Executive Stakeholder:** Chleo (CEO) — skeptical of AI, concerned that AI is an untrustworthy "black box."  
**Primary Use Case:** **Evidence-Grounded CV Tailoring Assistant ("Glass-Box RAG")** — retrieves strictly from a candidate's verified prior CV archive to draft role-specific CVs with inline source citations and explicit skill-gap flags for mandatory human-in-the-loop coach review.  
**Data Compliance Notice:** **100% public research benchmarks and synthetic data only.** Zero real client records and zero real personal data are stored or processed in this repository.

---

## Executive Summary (The Pitch for Chleo)

| Finding / Proof Point | Evidence in This Repo |
| :--- | :--- |
| **Why Tailoring Matters** | Synthetic pilot analysis (`n = 90` DE/PL mobile-gaming applications) shows manual coach-tailored CVs achieve a **37.0%** interview rate vs. **10.0%** for generic master CVs — nearly a **3.7x** lift. |
| **The Operational Bottleneck** | Manual tailoring consumes **85.0 minutes** and **4.6 days** per application, limiting coaches to tailoring only **30%** of outgoing applications during studio layoff waves. |
| **Validating Chleo's Fear** | Unverified, off-the-shelf AI cuts prep time to ~20 min but introduces factual errors or hallucinations in **47.8%** of drafts. |
| **The "Glass-Box" Proof of Concept** | Our 6-node **n8n POC** pulls strictly from a candidate's verified fact archive (`CV_Archive`), cites `[FACT_ID | SOURCE_CV_VERSION]` on every bullet, isolates missing JD requirements in an `identified_gaps` column, and flags every draft `Needs Coach Review`. |
| **Measured Observability (LangSmith)** | Across **10 traced synthetic JDs** (`bridgestep-cv-tailoring-r1`, `gpt-4o-mini`), average generation latency is **8.79 seconds** and average API cost is **0.0631 US cents ($0.000631)** per tailored CV. |
| **Business Case & Staged Risk** | Pilot build of **€16,000** (20 consultant days) + **~€31/mo** operating cost yields **€7,000/mo** in reclaimed coach capacity (**€4,083/mo** conservative), paying back in **~2.3 months** (**4.0 months** conservative) via a 2-week MVP -> 8-week single-office pilot -> 4-week rollout. |

---

## Repository Structure

```text
capstone-round1/
├── data/
│   ├── mobile_games_outplacement_synthetic.csv   # 90-row synthetic Tableau dataset
│   ├── data_documentation.md                     # Schema, empirical grounding & chart plan
│   ├── synthetic_cv_archive.csv                  # 46 verified CV facts across 3 fictional candidates
│   ├── synthetic_jds.csv                         # 10 synthetic DE/PL/EU-Remote mobile-gaming JDs
│   └── synthetic_outplacement_cv_tailoring_dataset_90_rows.md  # Raw 90-row synthetic dataset reference
├── research/
│   ├── sector_research.md                        # Req 1: DE/PL mobile games & outplacement research
│   ├── opportunities_risks.md                    # Req 2: Opportunity/risk map & EU AI Act red lines
│   └── use_cases.md                              # Req 3: 3 right-sized AI use cases for 110-person firm
├── dashboard/
│   ├── dashboard.twbx                            # Req 4: Packaged Tableau workbook
│   ├── dashboard_screenshot.png                  # Static preview of published Tableau dashboard
│   └── dashboard_documentation.md                # Req 4: Metrics, design choices & stakeholder story
├── n8n/
│   ├── workflow.json                             # Req 5: Importable 6-node n8n POC workflow
│   ├── workflow_documentation.md                 # Req 5: Node breakdown, guardrails & setup guide
│   └── screenshots/                              # Workflow execution screenshot
├── langsmith/
│   ├── run_langsmith_sample.py                   # Req 6: 10-run LangSmith traced benchmark script
│   ├── langsmith_sample_results.csv              # Per-JD latency, tokens, cost & gap counts
│   ├── langsmith_sample_outputs.json             # Full structured JSON drafts for human audit
│   ├── langsmith_summary.md                      # Req 6: Observability report for Chleo
│   └── screenshots/                              # LangSmith run list & single-trace drill-down
├── cost_estimation/
│   ├── cost_analysis.md                          # Req 7: 4-bucket sourced cost/value & sensitivity
│   └── timeline_estimate.md                      # Req 7: 14-week MVP -> Pilot -> Rollout roadmap
├── feedback/
│   └── round1_decision.md                        # Req 8: Post-review feedback log & KEEP/CHANGE gate
├── requirements.txt                              # Python dependencies for LangSmith script
├── .env.example                                  # Environment variable template (no secrets)
└── README.md
```

---

## Round 1 Deliverables Checklist

- [x] **Requirement 1 — Sector Research & Data:** `research/sector_research.md` + 90-row synthetic Tableau dataset & 46-fact CV archive (`data/`)
- [x] **Requirement 2 — Opportunity & Risk Mapping:** `research/opportunities_risks.md` (explicitly excluding EU AI Act High-Risk employer-side CV screening)
- [x] **Requirement 3 — Use Case Proposals:** `research/use_cases.md` (3 use cases calibrated to a medium-sized agency)
- [x] **Requirement 4 — Executive BI Dashboard:** `dashboard/dashboard.twbx` + `dashboard/dashboard_documentation.md`
- [x] **Requirement 5 — n8n Proof of Concept:** `n8n/workflow.json` + `n8n/workflow_documentation.md`
- [x] **Requirement 6 — LangSmith Monitoring Sample:** `langsmith/run_langsmith_sample.py` + 10-run trace report (`langsmith/langsmith_summary.md`)
- [x] **Requirement 7 — Cost & Timeline Estimate:** `cost_estimation/cost_analysis.md` + `cost_estimation/timeline_estimate.md`
- [x] **Requirement 8 — Packaging & Decision Gate:** `README.md`, `requirements.txt`, `.env.example`, and `feedback/round1_decision.md`

---

## Quickstart: Reproducing the Technical Demos

### 1. Run the LangSmith 10-Trace Monitoring Sample
```bash
# Activate the Python environment used by the project
conda activate bootcamp-env

# Install dependencies into that same environment
python -m pip install -r requirements.txt

# Configure API keys locally (never commit .env)
cp .env.example .env
# Edit .env with your OPENAI_API_KEY and LANGSMITH_API_KEY

# Execute all 10 synthetic JDs and regenerate LangSmith reports
python langsmith/run_langsmith_sample.py
```

### 2. Import the n8n Proof of Concept
1. Create a Google Spreadsheet with two tabs: `CV_Archive` (import `data/synthetic_cv_archive.csv`) and `Applications_Queue` (import `data/synthetic_jds.csv`).
2. In n8n, go to **Menu -> Import from File** and import `n8n/workflow.json`.
3. Connect your Google Sheets OAuth2 credentials and OpenAI API credential, select your spreadsheet in all three Google Sheets nodes, and add a new JD row to trigger a grounded draft. See `n8n/workflow_documentation.md` for full details.

### 3. Run the Round 2 Streamlit MVP
```bash
conda activate bootcamp-env
python -m pip install -r requirements.txt
python -m streamlit run mvp/app.py
```

The MVP reads the synthetic candidate archive and sample job descriptions from `data/`, and requires `OPENAI_API_KEY` and `LANGSMITH_API_KEY` in the local `.env` file.

---

## Next Steps (Round 2 Preview)
Pending instructor review and our `KEEP` / `CHANGE` confirmation in `feedback/round1_decision.md`, Round 2 will expand Use Case 1 into a full consulting package: a clickable Python/Streamlit MVP with `.docx` export and 20-case held-out evaluation, a 12/36-month ROI & 4-area risk register, EU AI Act + GDPR compliance documentation (including Art. 4 AI literacy and short DPIA), and a complete Go-To-Market & deployment plan.
