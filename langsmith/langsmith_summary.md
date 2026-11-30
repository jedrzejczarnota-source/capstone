# LangSmith Observability Report — 10-Run Monitoring Sample (Requirement 6)

**Run Timestamp:** 2026-11-30 11:10 UTC  
**LangSmith Project:** `bridgestep-cv-tailoring-r1`  
**Model:** `gpt-4o-mini` (`temperature=0.2`, strict JSON mode)  
**Data Scope:** 100% synthetic mobile-gaming JDs (`data/synthetic_jds.csv`) & CV archives (`data/synthetic_cv_archive.csv`)

---

## 1. Executive Summary (Showing Chleo Every Second & Every Cent)

| Metric | Measured Value (n = 10 Runs) |
| :--- | :--- |
| **Successful Structured Outputs** | 10 / 10 (100%) |
| **Average Latency per Tailored CV** | **8.79 s** (min 6.84 s / max 14.63 s) |
| **Average Tokens per Call** | **2199 tokens** |
| **Average API Cost per Tailored CV** | **0.0631¢** ($0.000632) |
| **Total Cost for All 10 Demo Runs** | **0.6314¢** ($0.00631) |
| **Projected API Spend @ 900 Drafts/Month** | **$0.57 / month** *(input for Requirement 7)* |

---

## 2. Per-Run Trace Breakdown

| JD ID | Candidate | Target Role & Studio | Latency (s) | Tokens | Cost (¢) | Citations | Gaps Flagged | Expected Gap (Human Audit Check) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| JD-01 | CAND-01 | Lead Product Manager — Casual Puzzle @ SpreePlay Studios | 9.16 | 2296 | 0.0657 | 8 | 2 | Japanese (JP) market localization launch experience; hands-on TikTok paid UA media buying |
| JD-02 | CAND-01 | Principal Product Manager — Hybrid-Casual New Games @ Polonia Arcade Interactive | 9.53 | 2262 | 0.0646 | 8 | 1 | Web3 / blockchain token economies and smart-contract NFT storefronts |
| JD-03 | CAND-01 | Head of Product — Direct-to-Consumer & Monetization Platform @ AlsterPulse AdTech | 8.65 | 2297 | 0.0672 | 9 | 2 | PCI-DSS Level 1 payment gateway certification management; B2B enterprise Salesforce CRM integrations |
| JD-04 | CAND-01 | Senior Product Manager — LiveOps & Growth @ BavariaTap Games | 14.63 | 2284 | 0.0671 | 9 | 2 | Production Python machine-learning / PyTorch churn model deployment |
| JD-05 | CAND-02 | Senior Economy & Systems Game Designer @ Krakow Citadel Games | 7.13 | 2165 | 0.0619 | 8 | 1 | C++ gameplay scripting in Unreal Engine 5 |
| JD-06 | CAND-02 | Senior Game Designer — Social Meta & Live Events @ Brandenburg Tactics GmbH | 7.37 | 2176 | 0.0622 | 8 | 2 | Native-level German (C2); Nintendo Switch / PS5 console TRC certification shipping experience |
| JD-07 | CAND-02 | Lead Systems Designer — Strategy & Tower Defense @ NordicHex Mobile | 7.87 | 2156 | 0.0617 | 8 | 1 | 3D character rigging in Blender; HLSL shader authoring |
| JD-08 | CAND-03 | Senior LiveOps Manager — Mobile F2P @ ElbeStar Games | 7.61 | 2104 | 0.0601 | 8 | 2 | Real-money gambling / UKGC sportsbook regulatory compliance |
| JD-09 | CAND-03 | Monetization & CRM Lifecycle Lead @ OdraPlay Entertainment | 6.84 | 2091 | 0.0582 | 8 | 2 | Polish language fluency; direct management of a 10-person customer support call center |
| JD-10 | CAND-03 | Head of LiveOps & Player Retention @ MitteFun Publishing | 9.16 | 2157 | 0.0627 | 9 | 2 | Building backend microservices in Go (Golang); Kubernetes cluster administration |

---

## 3. Why This Answers Chleo's "Black Box" Concern

* **Full Traceability:** Every run above is logged in LangSmith with exact retrieved candidate facts, system guardrails, generated bullets, and `[FACT_ID | SOURCE_CV_VERSION]` tags.
* **Predictable Unit Economics:** Measured token usage confirms AI API costs are fractions of a cent per tailored CV—meaning cost scales safely even during layoff waves.
* **Human Audit, Not AI Self-Grading:** The `expected_gap_for_human_audit` column is deliberately withheld from the LLM prompt so a human consultant can verify whether the AI flagged unbacked JD requirements instead of hallucinating them.

## 4. LangSmith Dashboard Screenshots

*(Drop 1–2 screenshots from your LangSmith project into `langsmith/screenshots/` before submission)*

* **10-Run Trace List (Latency & Cost):** `![LangSmith Trace List](screenshots/langsmith_runs.png)`
* **Single Trace Drill-Down (Input Facts → Cited Output):** `![LangSmith Trace Detail](screenshots/langsmith_trace_detail.png)`
