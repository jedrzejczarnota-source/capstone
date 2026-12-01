# ROI & Risk Assessment — Evidence-Grounded CV Tailoring Assistant

**Client:** *BridgeStep Career Partners* (fictional benchmark — ~110 employees; Berlin & Warsaw; 40 career coaches in the DE/PL Mobile Games Practice)  
**Target Use Case:** Use Case 1 — Evidence-Grounded CV Tailoring Assistant (Candidate-Side, Human-in-the-Loop RAG -> `.docx`)  
**Horizon:** 12-Month and 36-Month Financial Model + 4-Domain Risk Register  
**Currency & FX Convention:** All financial totals are stated in **EUR** using a conservative conversion rate of **1 USD = 0.95 EUR**.  
**Data Disclosure:** Operational baselines (85 min manual prep time; 37% vs. 10% interview rates) come from our synthetic market-calibrated model (`data/mobile_games_outplacement_synthetic.csv`). API latency (**8.79 s**) and unit API cost (**0.0631 US cents/CV**) are **measured** from our 10-run LangSmith benchmark (`bridgestep-cv-tailoring-r1`). External salary, consulting day-rate, and SaaS pricing figures reflect public 2026 DACH/vendor benchmarks linked in Section 6.

---

## 1. Executive Financial Summary

Standard ROI formula applied across all scenarios:

$$\text{ROI} = \left(\frac{\text{Net Benefit}}{\text{Total Cost}}\right) \times 100 = \left(\frac{\text{Quantified Value} - \text{Total Cost}}{\text{Total Cost}}\right) \times 100$$

| Scenario | Key Assumptions | 12-Month Total Cost | 12-Month Value | 12-Month Net Benefit | **12-Month ROI** | 36-Month Total Cost | 36-Month Value | 36-Month Net Benefit | **36-Month ROI** | Full-Program Break-Even |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Base Case** *(Reclaimed Capacity)* | 60 min saved/CV · 75% Y1 / 80% Y2–3 adoption · 100% capacity valued | €29,441 | €235,200 | €205,759 | **698.9%** | €38,369 | €907,200 | €868,831 | **2,264.4%** | **Month 5** *(M4.05)* |
| **Conservative Case** *(Slower Review & Adoption)* | 35 min saved/CV · 60% steady-state adoption · 100% capacity valued | €29,441 | €109,025 | €79,584 | **270.3%** | €38,369 | €403,025 | €364,656 | **950.4%** | **Month 6** *(M5.30)* |
| **Severe Stress Test** *(Cash Realization Only)* | 24 min saved/CV · 50% adoption · **only 50% of freed hours convert to cash** | €29,441 | €31,150 | €1,709 | **+5.8%** | €38,369 | €115,150 | €76,781 | **200.1%** | **Month 12** *(M11.45)* |

**Executive Takeaway for Chleo:** Even under a severe stress test—assuming coaches save only 24 minutes per CV, half the team refuses to adopt the tool, and only half of saved hours translate into avoided surge-contractor spend—the project still breaks even inside Year 1 (**+5.8% 12-month ROI**) and returns **200.1% over 36 months**. Meanwhile, maximum financial exposure during the 8-week pilot is ring-fenced at **€18,093** before BridgeStep ever signs off on full rollout.

---

## 2. Cost Breakdown (Upfront & Ongoing)

### 2.1 One-Time Upfront & Implementation Costs (€26,000 Total)

| Cost Item | Timing | Calculation & Benchmark Basis | Cost (EUR) | Provenance |
| :--- | :--- | :--- | :---: | :--- |
| **Phase 1 — Working MVP & `.docx` Pipeline** | Month 1 | 10 consultant days @ €800/day (Streamlit UI, side-by-side citation QA, `.docx` export, 20-JD held-out audit) | **€8,000** | Market Benchmark (Malt / Freelancermap 2026) |
| **Phase 2 — Pilot Readiness, Guardrails & Art. 4 Training** | Months 1–3 | 10 consultant days @ €800/day (PII-masking workflow, EU AI Act Art. 4 coach literacy workshop, 8-week pilot calibration) | **€8,000** | Market Benchmark |
| **External DPO / GDPR Legal Sign-Off Allowance** | Month 1 | External German DPO review of DPIA, OpenAI EU DPA, and candidate privacy notice | **€2,000** | Estimate (added post-Round 1) |
| *Subtotal: Pilot Ring-Fenced CapEx (Before Go/No-Go Gate)* | *Months 1–3* | *Maximum one-time spend if Pilot fails Go/No-Go at Week 10* | ***€18,000*** | |
| **Phase 3 — Production Hardening & DE/PL Rollout** | Month 4 *(conditional on Pilot GO)* | 10 consultant days @ €800/day (EU Frankfurt Postgres/`pgvector` migration, SSO with IT, automated 30-day erasure, Warsaw & Berlin onboarding) | **€8,000** | Market Benchmark |
| **Total One-Time Upfront Investment** | **Months 1–4** | **30 consultant days + external DPO review** | **€26,000** | |

*Non-Cash Internal Effort (Tracked Separately):* ~4 days of BridgeStep's internal IT generalist time (SSO/hosting setup) and ~4 hours per pilot coach for onboarding and Week 3 stopwatch timing. These are existing salaried roles and do not represent incremental cash outlay.

### 2.2 Ongoing Monthly Operating Costs (OpEx)

| Operating Component | Pilot Phase (Months 1–3 · 200 CVs/mo) | Production Rollout (Months 4–36 · up to 1,000 CVs/mo) | Basis & Source |
| :--- | :---: | :---: | :--- |
| **AI API Calls (`gpt-4o-mini`)** | €0.24 / mo *(rounded to €0.35 in total)* | **€2 / mo** *(exact €1.32/mo incl. 2x retry buffer + 10% OpenAI EU Data Residency uplift)* | Measured LangSmith **$0.000631/CV** (`bridgestep-cv-tailoring-r1`) + OpenAI EU Data Residency pricing |
| **App Hosting & EU Database** | €6.65 / mo *(Render Starter)* | **€45 / mo** *(Render Standard Frankfurt ~$25 + Managed EU PostgreSQL/`pgvector` ~$20)* | Public 2026 Render pricing (EU Frankfurt) |
| **Workflow Automation (n8n)** | €24.00 / mo *(n8n Cloud Starter)* | **€50 / mo** *(n8n Cloud Pro, annual billing)* | Public 2026 n8n pricing |
| **Observability (LangSmith EU)** | €0.00 / mo *(Developer Free, 5k traces)* | **€75 / mo** *(Plus Tier: 2 seats x $39 x 0.95 FX, EU endpoint)* | Public 2026 LangSmith pricing |
| **Maintenance & Compliance Reserve** | €0 / mo *(covered by pilot retainer)* | **€200 / mo** *(€2,400/yr = 3 consultant days/yr for model updates, prompt tuning & annual audit)* | Consulting Estimate |
| **Total Monthly OpEx** | **€31 / mo** | **€372 / mo** *(€4,464 / year)* | |

* **Year 1 Total OpEx (Months 1–12):** $(3 \times \text{€}31) + (9 \times \text{€}372) = \text{€}93 + \text{€}3,348 = \mathbf{\text{€}3,441}$
* **Years 2–3 Total OpEx (Months 13–36):** $24 \times \text{€}372 = \mathbf{\text{€}8,928}$
* **12-Month Total All-In Cost:** $\text{€}26,000 + \text{€}3,441 = \mathbf{\text{€}29,441}$
* **36-Month Total All-In Cost:** $\text{€}26,000 + \text{€}12,369 = \mathbf{\text{€}38,369}$

---

## 3. Quantified Business Value & Phased 12/36-Month Cashflow

### 3.1 Value Mechanics & Capacity-vs.-Cash Discipline

$$\text{Monthly Value} = \text{Adopted Monthly CVs} \times \left(\frac{\text{Minutes Saved per CV}}{60}\right) \times \text{Blended Coach Hourly Cost (€35/hr)}$$

* **Blended Fully Loaded Coach Rate (€35/hr):** StepStone Germany 2026 reports median gross salary for *Outplacement-Manager* at **€50,600/year** (Gehalt.de Berlin ~€4,708/mo). Including ~21% German employer social contributions (€61,226/yr) across 1,680 productive hours equals **€36.44/hr** in Berlin; blending conservatively with BridgeStep's Warsaw office yields **€35.00/hr**.
* **How Capacity Translates to Business Value:** BridgeStep does **not** fire coaches to realize ROI. Reclaimed hours generate tangible value through:
  1. **Avoided Freelance Surge Contractors:** Absorbing sudden game-studio layoff waves (20–50 displaced developers at once) without hiring external interim coaches (€65–€90/hr).
  2. **Higher Client Placement Performance:** Shifting freed hours from Word formatting into interview prep and converting more candidates from generic master CVs (10% modeled interview rate) to tailored CVs (37% modeled interview rate)—strengthening B2B contract renewals.
  3. **Conservative Validation Gate:** Because the 60-minute time saving is the single highest-leverage assumption in this model, **Pilot Week 3 includes a mandatory stopwatch timing study** across 10 real coach sessions before releasing the €8,000 Phase 3 budget.

### 3.2 Phased Base Case Cashflow (Months 1–36)

| Period | Active Footprint & Adoption | Monthly CVs Tailored | Period Value (Base: 60 min @ €35/hr) | Period Total Cost (CapEx + OpEx) | Period Net Benefit | Cumulative Net Benefit |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Month 1** | MVP Build & DPO Review (0% live) | 0 | €0 | €18,031 | -€18,031 | -€18,031 |
| **Month 2** | Berlin Pilot M1 (8 coaches · 80% adoption) | 160 | €5,600 | €31 | +€5,569 | -€12,462 |
| **Month 3** | Berlin Pilot M2 (8 coaches · 80% adoption) | 160 | €5,600 | €31 | +€5,569 | -€6,893 |
| **Month 4** | Rollout Hardening & Onboarding (40% practice) | 400 | €14,000 | €8,372 | +€5,628 | -€1,265 |
| **Months 5–12** *(8 mos)* | Full DE/PL Practice (40 coaches · 75% adoption) | 750 / mo | €210,000 *(€26,250/mo)* | €2,976 *(€372/mo)* | +€207,024 | **+€205,759** |
| **12-Month Total** | | **6,720 CVs** | **€235,200** | **€29,441** | **+€205,759** | **ROI: 698.9%** |
| **Months 13–36** *(24 mos)* | Mature Steady State (40 coaches · 80% adoption) | 800 / mo | €672,000 *(€28,000/mo)* | €8,928 *(€372/mo)* | +€663,072 | **+€868,831** |
| **36-Month Total** | | **25,920 CVs** | **€907,200** | **€38,369** | **+€868,831** | **ROI: 2,264.4%** |

### 3.3 Break-Even Analysis

* **Full-Program Break-Even (Base Case):** Entering Month 5, cumulative deficit is only **€1,265** against Month 5 net monthly value of **€25,878** (€26,250 value minus €372 OpEx). Full investment is recovered **~2 days into Month 5 (Month 4.05)**.
* **Pilot-Only Break-Even (If BridgeStep Never Scales Beyond Berlin):** Recovering the €18,031 Month 1 capex at €5,569/month net pilot value takes **3.24 pilot months** (Month 4.24 from kickoff).
* **Conservative Break-Even (35 min saved, 60% adoption):** Cumulative deficit entering Month 6 is €3,562 against €11,878/month net value, reaching break-even in **early Month 6 (Month 5.30)**.
* **Stress-Test Break-Even (24 min saved, 50% adoption, 50% cash realization):** Breaks even in **Month 12 (Month 11.45)**, proving downside resilience.

---

## 4. Assumptions Register

| Parameter | Assumed Value | Provenance Tag | Validation Plan |
| :--- | :--- | :---: | :--- |
| **Target Practice Size** | 40 coaches (Berlin & Warsaw); 25 tailored CVs/coach/mo max | *Estimate* | Confirm with Head of Coaching in Discovery Week 1 |
| **Manual Baseline Prep Time** | 85 minutes / tailored CV | *Synthetic Benchmark* | Baseline stopwatch measurement of 10 manual CVs in Pilot Week 3 |
| **AI-Assisted Time Saved** | 60 min (Base) / 35 min (Conservative) / 24 min (Stress) | *Estimate* | Replace with measured Pilot Week 3–8 coach time logs before Phase 3 GO |
| **AI API Unit Cost & Latency** | $0.000631/CV (8.79s) x 2x retry buffer + 10% EU residency | *Measured (LangSmith)* | Tracked continuously in LangSmith EU dashboard |
| **Freelance AI Consultant Day Rate** | €800 / day (Germany/DACH) | *Market Benchmark* | Fixed-price milestone SOW before Phase 1 kickoff |
| **Coach Fully Loaded Hourly Cost** | €35.00 / hour (DE/PL blended) | *Market Benchmark* | Confirm exact internal payroll rate with BridgeStep Finance |
| **Pilot -> Rollout Adoption Ramp** | 0% M1 -> 80% pilot M2–3 -> 40% M4 -> 75% M5–12 -> 80% Y2–3 | *Estimate* | Monitored weekly via MVP usage logs; requires >= 70% pilot adoption for GO |

---

## 5. Multi-Domain Risk Matrix (8 Risks Across 4 Areas)

Scoring scale: **Likelihood** (`1` Rare to `5` Almost Certain) × **Impact** (`1` Minor to `5` Severe) = **Risk Score** (`1–6` Low, `8–12` Medium, `15–25` High).

| ID | Domain | Risk Description | Likelihood (1–5) | Impact (1–5) | Score | Level | Owner | Concrete Mitigation & Control |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **R-01** | **Regulatory (EU AI Act)** | **Scope creep into Annex III High-Risk recruitment:** A corporate client asks BridgeStep to use the tool to rank or shortlist job applicants for hiring, inadvertently triggering High-Risk compliance duties (applicable Dec 2, 2027). | 2 | 5 | **10** | Medium | CEO & DPO | Enforce hard contractual & product red lines: tool is strictly candidate-side drafting only. Never build scoring/ranking APIs; require DPO sign-off for any new feature touching employer workflows. |
| **R-02** | **Regulatory (GDPR)** | **Unlawful PII processing or US data transfer:** Coaches upload real candidate CVs containing contact details or accidental Art. 9 sensitive data (health/photo/union) to US-hosted services without a signed DPA or EU residency. | 3 | 5 | **15** | **High** | DPO & IT | Keep Round 1–2 100% synthetic. Before Pilot Week 3: enforce automated PII masking before LLM calls, activate **OpenAI EU Data Residency + Zero Data Retention + DPA**, host DB on **EU Frankfurt PostgreSQL/`pgvector`** (rejecting US-only Pinecone free tier), and auto-purge CVs after 30 days. |
| **R-03** | **Technical** | **Hallucinated skill or metric reaches a hiring studio:** LLM invents an unverified tool or inflates metrics, damaging candidate credibility and BridgeStep's B2B reputation. | 2 | 5 | **10** | Medium | AI Lead & Coaches | Low temperature (`0.15`), strict evidence-only system prompt, inline `[FACT_ID | SOURCE_CV]` tags, deterministic regex citation check (non-LLM), side-by-side source QA table, and mandatory coach HITL checkbox before `.docx` export. |
| **R-04** | **Technical** | **False-gap over-flagging discourages qualified candidates:** AI incorrectly flags a met requirement as a gap (observed once in Round 1 `JD-08`: flagging "5+ yrs LiveOps" despite 7 verified years), causing a candidate to skip a strong role. | 3 | 3 | **9** | Medium | AI Lead | Explicit anti-false-gap prompt rule checking numeric thresholds; structured full-archive retrieval per candidate (100% recall, avoiding naive `top-k` drops); human-audited 20-JD held-out test measuring *False Gaps Raised* (target <= 5%). |
| **R-05** | **Technical** | **Vendor API outage, rate limit, or silent model drift:** OpenAI API downtime or a model behavior update degrades JSON formatting or latency during a layoff surge. | 2 | 3 | **6** | Low | IT & AI Lead | Graceful `try/except` error handling with 45s timeout; pinned model snapshot versioning; weekly LangSmith latency/error alerts; provider-agnostic LangChain wrapper enabling 1-day switch to Azure OpenAI EU or Anthropic Claude EU. |
| **R-06** | **Ethical** | **CV homogenization & cross-border framing bias:** Over-reliance on one LLM template erodes candidate voice or subtly penalizes non-native English phrasing and career breaks. | 3 | 3 | **9** | Medium | Head of Coaching | Separate non-negotiable language blockers (`language_alerts`) from soft preferences; deliver drafts strictly as editable `.docx` files so coaches preserve personal tone; spot-check 20% of pilot drafts for stylistic diversity and fair framing. |
| **R-07** | **Operational** | **Coach skepticism or "automation bias" (rubber-stamping):** Coaches either refuse to adopt the tool out of job-loss fear (dropping adoption < 70%) or blindly tick the approval box without checking citations. | 3 | 4 | **12** | Medium | Head of Coaching & CEO | Recruit 8 volunteer pilot coaches as peer champions; tie KPIs to *reclaimed coaching time*, never headcount cuts; deliver EU AI Act Art. 4 AI literacy workshop; audit 20% of exported drafts monthly to catch rubber-stamping. |
| **R-08** | **Operational** | **Realized time savings fall below 60 min/CV:** Actual coach review and Word formatting take 50+ minutes instead of 25 minutes, delaying financial payback. | 3 | 3 | **9** | Medium | Head of Coaching | Built side-by-side citation table specifically to accelerate tick-through QA; run Week 3 stopwatch timing study; apply Week 10 Pilot Go/No-Go gate (<= 25 min target; even 35 min saved still yields 270% 12-mo ROI). |

---

## 6. Sourced References

1. **Internal LangSmith Benchmark (Measured):** `langsmith/langsmith_summary.md` (`bridgestep-cv-tailoring-r1`, `n = 10` runs, `gpt-4o-mini`, Nov 2026: 8.79s avg latency, 0.0631 US cents/CV).
2. **OpenAI API Pricing & EU Data Residency:** [OpenAI API Pricing](https://openai.com/api/pricing/) (`gpt-4o-mini`: $0.15/1M input, $0.60/1M output) & [OpenAI Data Residency Documentation](https://developers.openai.com/api/docs/guides/data-residency) (EU residency endpoints + 10% uplift on post-March 2026 eligible models).
3. **German Freelance AI Consulting Day Rates:** [Malt Germany Freelance Barometer](https://www.malt.de/) (Data/AI & Consulting median €739–€875/day) & [Freelancermap Freelancer Compass 2026](https://www.freelancermap.de/marktstudie) (DACH IT/AI hourly benchmarks €91–€103/hr).
4. **German Outplacement / Career Coach Salaries:** [StepStone Gehaltsreport Germany](https://www.stepstone.de/gehalt/Outplacement-Manager.html) (*Outplacement-Manager* median €50,600/yr) & [Gehalt.de](https://www.gehalt.de/) (Berlin *Karriereberater / Outplacement-Berater*).
5. **Cloud & Observability Vendor Tiers (2026):** [n8n Cloud Pricing](https://n8n.io/pricing/), [LangSmith Pricing](https://www.langchain.com/pricing), and [Render Pricing](https://render.com/pricing).