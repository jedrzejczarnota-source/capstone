# Tableau Dashboard Documentation — BridgeStep CV Tailoring Opportunity (Requirement 4)

**Workbook File:** `dashboard/dashboard.twbx` *(published via Tableau Public)*  
**Data Source:** `data/mobile_games_outplacement_synthetic.csv` (**100% synthetic data**, `n = 90` applications, 13 columns)  
**Target Audience:** Chleo (CEO, *BridgeStep Career Partners*) and Coaching Practice Leads  
**Communication Goal:** Show—using concrete numbers rather than AI hype—why the current manual workflow cannot scale, why Chleo is right to distrust generic "black-box" AI, and why an evidence-grounded RAG assistant bridges the gap.

---

## 1. Executive Narrative & Visual Design

The dashboard is designed as a **single-screen executive communication layer** with a consistent three-color encoding across every comparison chart so Chleo can scan the trade-off in under 30 seconds:

* **Teal / Dark Blue (`Manual Coach-Tailored`):** High quality and strong interview conversion, but slow and resource-intensive.
* **Coral / Red (`Unverified Generic AI`):** Fast, but introduces severe hallucination and factual-error risk—validating Chleo's skepticism.
* **Neutral Gray (`Generic Master CV`):** Fast status quo, but misses job-description alignment and stalls candidate placements.

---

## 2. Dashboard Metrics & Analytical Takeaways

| Visual / Metric | Calculation in Tableau | Key Figures (`n = 90`) | Message for Chleo |
| :--- | :--- | :--- | :--- |
| **1. Interview Rate by Method** | `AVG(interview_invited)` formatted as `%` | Manual: **37.0%** \| Generic AI: **21.7%** \| Generic CV: **10.0%** | Tailoring nearly **quadruples (3.7x)** interview invitations in the competitive DE/PL mobile games market. |
| **2. Prep Time & Turnaround** | `AVG(prep_time_minutes)` + label `AVG(turnaround_days)` | Manual: **85.0 min (4.6d)** \| Generic AI: **19.7 min (1.7d)** \| Generic CV: **15.6 min (1.3d)** | Manual quality does not scale during studio layoff surges—each tailored CV consumes nearly 1.5 hours of coach time. |
| **3. Factual Error Rate** *(Coral Highlight)* | `AVG(factual_error_flag)` formatted as `%` | Unverified AI: **47.8%** \| Manual: **3.7%** \| Generic CV: **0.0%** | **Proves Chleo's concern is valid:** nearly half of unverified generic AI drafts contain invented skills or metrics—justifying evidence-grounded RAG + coach review. |
| **4. Current Volume Mix** | `COUNT(application_id)` + `% of Total` | Generic CV: **40 (44.4%)** \| Manual: **27 (30.0%)** \| Generic AI: **23 (25.6%)** | **70% of current applications** either underperform (generic CVs) or carry high reputational risk (unverified AI). |
| **5. Cross-Border Flows (DE & PL)** | Heatmap: `candidate_country` x `target_country` (`COUNT`) | **63.3%** cross-border (57 of 90 apps across DE, PL, and EU-Remote hubs) | English-first EU hiring corridors create varied regional role expectations, compounding tailoring effort across Berlin and Warsaw offices. |

*(Interactive filter included on `role_family` / `seniority` where applicable so stakeholders can inspect bottlenecks across Product & LiveOps, Engineering, Game Design, UA/Marketing, Art/UI, and QA/Production.)*

---

## 3. Data Transparency & Caveats

* **Synthetic Benchmark Disclosure:** Because BridgeStep's live client data is unavailable prior to engagement (and real personal data is strictly prohibited under project rules), all 90 records are synthetic and calibrated to public 2025–2026 industry benchmarks documented in `research/sector_research.md` and `data/data_documentation.md`.
* **Next Validation Step (Round 2 / Pilot Week 3):** Replace synthetic timing and conversion estimates with anonymized operational logs from the 8-coach Berlin pilot.

---

## 4. Dashboard Preview

*(Ensure your exported screenshot filename matches the link below)*

![BridgeStep Executive Tableau Dashboard](dashboard_screenshot.png)