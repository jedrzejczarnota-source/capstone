# Cost & Value Analysis — Evidence-Grounded CV Tailoring Assistant (Requirement 7)

**Client:** *BridgeStep Career Partners* (Medium-sized Outplacement & Career Coaching Agency, ~110 employees, Berlin & Warsaw)  
**Scope:** Use Case 1 — Evidence-Grounded CV Tailoring Assistant (RAG -> `.docx`, Human-in-the-Loop)  
**Stage:** Round 1 Consulting Estimate (preliminary budgeting & payback; full 12/36-month ROI & risk register follow in Round 2)  
**Currency & FX Assumption:** All summary totals are reported in **EUR** using a conservative conversion rate of **1 USD = 0.95 EUR**.

---

## 1. Executive Summary

| Financial Metric | 8-Coach Pilot (200 CVs / mo) | Full Games-Practice Rollout (40 Coaches · 1,000 CVs / mo) |
| :--- | :---: | :---: |
| **One-Time Build & Onboarding Cost** | **€16,000** *(20 consultant days)* | **€24,000** *(cumulative: +10 days hardening & rollout)* |
| **Measured AI API Cost (with 2x Retry Buffer)** | **€0.24 / month** *(USD 0.25)* | **€1.20 / month** *(USD 1.26)* |
| **Tools & Hosting Cost** | **€30.65 / month** *(€0 on free/self-hosted sandbox)* | **€147.85 / month** |
| **Total Monthly Operating Cost** | **~€31 / month** | **~€149 / month** |
| **Estimated Monthly Reclaimed Capacity (Base: 60 min saved/CV)** | **€7,000 / month** *(200 coach hrs)* | **€35,000 / month** *(1,000 coach hrs)* |
| **Estimated Monthly Reclaimed Capacity (Conservative: 35 min saved/CV)** | **€4,083 / month** *(117 coach hrs)* | **€20,417 / month** *(583 coach hrs)* |
| **Simple Payback on Build Investment** | **~2.3 months** *(~4.0 mo conservative)* | **< 1 month** *(post-rollout run rate)* |

**Core Takeaway for Chleo:** Contrary to the fear that "AI costs spiral out of control," our live 10-run LangSmith benchmark proves that **LLM API spend is negligible**—less than one-tenth of a US cent per tailored CV. Over 98% of the investment sits in **people, guardrails, and coach training**, and the tool pays back its pilot build within one quarter even under conservative time-saving assumptions.

---

## 2. Explicit Scope & Operational Assumptions

Every number in this estimate is tagged as either **Measured** (from our Requirement 6 LangSmith runs), **Market Benchmark** (from public 2026 DACH/vendor pricing), or **Estimate** (consulting assumption to verify with BridgeStep finance during discovery):

| Parameter | Assumption | Basis / Provenance |
| :--- | :--- | :--- |
| **Total Coaches vs. Target Practice** | ~60 coaches company-wide; **40 coaches** in the active DE/PL Mobile & Digital Games practice | *Estimate* (consistent with `research/sector_research.md`) |
| **Pilot Footprint** | **8 coaches** in one hub office (Berlin), drafting **25 tailored CVs/coach/month** = **200 CVs/month** | *Estimate* (~15–20 active candidates/coach) |
| **Full Rollout Footprint** | **40 coaches** (Berlin + Warsaw), **25 tailored CVs/coach/month** = **1,000 CVs/month** | *Estimate* |
| **Manual Baseline Prep Time** | **85 minutes** per tailored CV (4.6-day turnaround) | *Benchmark* (`data/mobile_games_outplacement_synthetic.csv`) |
| **AI-Assisted Workflow Time** | **8.79 sec** AI generation + **25 min** coach verification, `.docx` polish & candidate alignment = **~25 min total** | *Measured* (LangSmith latency) + *Estimate* (human QA time) |
| **Time Saved per Tailored CV** | **60 min** (Base case) / **35 min** (Conservative sensitivity case, assuming 50 min coach review) | *Estimate* |
| **API Retry / Regeneration Buffer** | **2.0x multiplier** on measured per-CV API cost (covers coach re-runs, prompt tweaks, and minor edits) | *Estimate* (prudent engineering buffer) |

---

## 3. Four-Bucket Cost & Value Breakdown

### Bucket 1: One-Time Build & Implementation (People's Time)
* **Market Benchmark Rate:** **€800 / day** for a senior freelance AI Solutions Consultant / Engineer in Germany.
  * *Sources:* Malt Germany Freelance Barometer (median €739/day for Data & AI experts; €875/day for Management/Tech Consultants); Freelancermap 2026 DACH IT/AI Freelancer Compass (€91–€103/hour, or €728–€824/8-hour day).
* **Pilot Build (20 consultant days = €16,000):**
  * *MVP & `.docx` Pipeline (10 days — €8,000):* Per-candidate RAG ingestion of uploaded prior CVs, strict anti-hallucination prompting, clean `.docx` export, error handling, LangSmith tracing, and 20-case held-out quality testing.
  * *Pilot Readiness, Compliance Prep & Training (10 days — €8,000):* PII-redaction pre-step, GDPR/EU AI Act documentation support with BridgeStep's DPO, EU AI Act **Art. 4 AI Literacy workshop** for the 8 pilot coaches, and weekly prompt/UX iteration during the 8-week pilot.
* **Rollout Hardening (Additional 10 consultant days = +€8,000; Cumulative €24,000):**
  * Single Sign-On (SSO) / role-based access with BridgeStep's IT generalist, EU-region API & data-retention hardening, Warsaw & Berlin onboarding sessions, and standard operating procedures (SOPs).
* *Internal BridgeStep Effort (Non-Cash Opportunity Cost):* ~3–5 days of internal IT generalist time and ~4 hours per pilot coach for onboarding and feedback interviews.

### Bucket 2: AI API Calls (Measured via LangSmith)
* **Measured Baseline (Requirement 6 — Project `bridgestep-cv-tailoring-r1`):**
  * Model: `gpt-4o-mini` (`temperature=0.2`, strict JSON mode; OpenAI published list price: **USD 0.15 / 1M input tokens**, **USD 0.60 / 1M output tokens**).
  * Across **10 synthetic mobile-gaming JDs**, average latency was **8.79 seconds** and average API cost was **0.0631 US cents** (**USD 0.000631**) per tailored CV.
* **Buffered Unit Cost:** Applying a **2x safety factor** for occasional coach regenerations yields:
  $$\text{Buffered Cost per CV} = \text{USD } 0.000631 \times 2 = \text{USD } 0.001262 \approx \text{€}0.0012$$
* **Monthly API Spend:**
  * *Pilot (200 CVs/mo):* $200 \times \text{USD } 0.001262 = \text{USD } 0.25/\text{mo} \approx \text{€}0.24/\text{mo}$
  * *Full Rollout (1,000 CVs/mo):* $1,000 \times \text{USD } 0.001262 = \text{USD } 1.26/\text{mo} \approx \text{€}1.20/\text{mo}$
  * *Note on Model Upgrade Option:* Even if BridgeStep upgrades to a flagship model (~15x more expensive than `gpt-4o-mini`) for complex Lead/Executive CVs, monthly API spend at full rollout would still remain under **€20/month**.

### Bucket 3: Tools, Observability & Hosting
All vendor tiers are sourced from public pricing pages as of 2026:

| Component | Pilot Tier (8 Coaches) | Pilot Cost / mo | Production Tier (40 Coaches) | Production Cost / mo |
| :--- | :--- | :---: | :--- | :---: |
| **Workflow Automation (n8n)** | n8n Cloud Starter *(€24/mo monthly; or €0 self-hosted)* | €24.00 | n8n Cloud Pro *(€50/mo billed annually)* | €50.00 |
| **Observability (LangSmith)** | Developer Free Tier *(up to 5,000 traces/mo)* | €0.00 | Plus Tier *(2 seats x USD 39/mo; 10,000 traces/mo)* | €74.10 |
| **MVP App Hosting (Render / Streamlit)** | Render Starter *(USD 7/mo; or €0 Streamlit Community Cloud for synthetic demo)* | €6.65 | Render Standard *(USD 25/mo, EU Frankfurt region)* | €23.75 |
| **Executive BI (Tableau)** | Tableau Public *(synthetic pitch dashboard)* | €0.00 | Existing BI / Tableau Viewer *(optional)* | €0.00 |
| **AI API Calls (OpenAI)** | Measured `gpt-4o-mini` x 2x buffer | €0.24 | Measured `gpt-4o-mini` x 2x buffer | €1.20 |
| **Total Monthly Operating Cost** | | **€30.89 (~€31)** | | **€149.05 (~€149)** |

*(Zero-cost sandbox option: During Weeks 1–2 prototyping with synthetic data only, self-hosted n8n + Streamlit Community Cloud + LangSmith Developer keep fixed tool spend at **€0/month**.)*

### Bucket 4: Business Value (Reclaimed Career Coach Capacity)
* **Hourly Coach Cost Benchmark:** **€35.00 / hour** (conservative blended fully loaded rate across Berlin & Warsaw).
  * *Sources:* StepStone Germany 2026 reports median gross salary for *Outplacement-Manager / Career Coach* at **€50,600/year** (Gehalt.de Berlin median ~€4,708/month). Adding ~21% German employer social security contributions gives ~€61,226/year; dividing by 1,680 productive working hours/year equals **€36.44/hour** in Germany. Blending slightly downward to reflect BridgeStep's Warsaw office yields a conservative **€35.00/hour**.
* **Monthly Value Calculation:**
  $$\text{Monthly Value} = \text{Monthly CVs} \times \frac{\text{Minutes Saved}}{60} \times \text{€}35/\text{hr}$$
  * *Pilot Base Case (200 CVs, 60 min saved):* $200 \times 1.0 \times \text{€}35 = \text{€}7,000/\text{month}$ (**200 hours/month reclaimed**)
  * *Pilot Conservative Case (200 CVs, 35 min saved):* $200 \times \frac{35}{60} \times \text{€}35 = \text{€}4,083/\text{month}$ (**117 hours/month reclaimed**)
  * *Full Rollout Base Case (1,000 CVs, 60 min saved):* $1,000 \times 1.0 \times \text{€}35 = \text{€}35,000/\text{month}$ (**1,000 hours/month reclaimed**)
* **Important Consulting Caveat (Capacity vs. Cash):** Reclaimed coach hours do **not** represent headcount reductions. For a medium-sized outplacement agency, value materializes by (a) absorbing sudden studio layoff surges without hiring expensive temporary contractors, (b) shifting ~15–20% of coach time toward higher-margin mock interviews and placement coaching, and (c) converting more generic-CV candidates to tailored CVs (where synthetic benchmark interview rates jump from **10% to 37%**).

---

## 4. Payback & Sensitivity Check (Pilot Phase — €16,000 Build)

Because API and hosting fees (~€31/mo) are negligible, **payback is driven almost entirely by coach adoption and actual review speed**:

| Scenario | Monthly CVs Using Tool | Net Time Saved / CV | Monthly Gross Value | Monthly Net Value (after €31 OpEx) | Simple Payback on €16,000 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Base Case** *(Target Pilot)* | 200 (100% of pilot target) | 60 min | €7,000 | €6,969 | **2.3 months** |
| **Conservative Review Speed** | 200 | 35 min | €4,083 | €4,052 | **4.0 months** |
| **Low-Adoption Stress Test** | 100 (50% adoption) | 25 min | €1,458 | €1,427 | **11.2 months** |

**What This Tells Chleo:** Even if coaches take **50 minutes** instead of 25 minutes to verify each draft, the pilot still pays back in **4 months**. Conversely, if coaches do not trust the tool and adoption drops to 50%, payback stretches to nearly a year—confirming why **transparency (citations + LangSmith) and coach training** are the highest-ROI investments in the project.

---

## 5. Cost Risks & Items to Validate Before Round 2

1. **EU Data-Residency / Enterprise LLM Tier:** Moving from standard OpenAI API (with Data Processing Addendum & zero-data-retention) to Azure OpenAI EU (Sweden/Germany) or LangSmith EU Enterprise may add €50–€150/month in fixed cloud overhead—still well within the business case.
2. **External Legal / DPO Review Fee:** If BridgeStep relies on an external German Data Protection Officer (DPO) to sign off on the GDPR DPIA and DPA, budget an additional **€1,500–€3,000** one-time legal review allowance.
3. **Coach Real-Time Timing Study:** During Week 3 of the pilot, time 10 real coach sessions with a stopwatch to replace the estimated 60-minute time saving with verified internal data.

---

### Sources
1. **LangSmith Benchmark (Internal):** `langsmith/langsmith_summary.md` (`bridgestep-cv-tailoring-r1`, n = 10 synthetic runs, `gpt-4o-mini`, Nov 2026).
2. **OpenAI API Pricing:** `openai.com/api/pricing` (`gpt-4o-mini`: USD 0.15/1M input tokens, USD 0.60/1M output tokens).
3. **Freelance Consultant Rates (Germany/DACH):** Malt Freelance Barometer Germany (Data/AI & Consulting day rates) & Freelancermap Freelancer Compass 2026 (DACH IT/AI hourly benchmarks).
4. **Career Coach / Outplacement Salaries:** StepStone Gehaltsreport Germany 2026 (*Outplacement-Manager* median €50,600/yr) & Gehalt.de Berlin (*Karriereberater / Outplacement-Berater*).
5. **Tooling & Cloud Hosting Pricing:** Official 2026 pricing pages for n8n Cloud (`n8n.io/pricing`), LangSmith (`smith.langchain.com/pricing`), Render (`render.com/pricing`), and Tableau Public.