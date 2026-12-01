# Strategic Deployment & Commercialisation Plan — BridgeStep Career Partners

**Client:** *BridgeStep Career Partners* (~110 employees; Berlin & Warsaw; 40 career coaches in the DE/PL Mobile Games Practice)  
**Target Solution:** *Evidence-Grounded CV Tailoring Assistant* ("Glass-Box RAG" -> Editable `.docx`, Candidate-Side Only)  
**Strategic Objective:** Move safely from a synthetic Proof of Concept to an internal production tool across Berlin and Warsaw in **14 weeks**, then leverage the verified capability as a commercial differentiator in B2B corporate outplacement RFPs (Months 4–12+).

---

## 1. Staged Deployment Roadmap (POC -> Pilot -> Full Deployment -> Scale)

To respect CEO Chleo's skepticism and cap financial risk, deployment is gated across four phases. BridgeStep never commits Phase 3 rollout capital (€8,000) until the 8-week single-office pilot proves its value on real coaching workflows.

```text
PHASE                               TIMELINE       CAPEX     SCOPE & KEY MILESTONE
────────────────────────────────────────────────────────────────────────────────────────────
Phase 0: Discovery & Hardened POC   Completed      —         Synthetic Tableau model, 8-node
         (Round 1 -> Round 2)                                loop-free n8n POC, 10 LangSmith runs
Phase 1: Working MVP & 20-JD QA     Weeks 1–2      €10,000   Streamlit MVP + .docx export, 20-JD
         (Pre-Pilot Readiness)                     (incl.    human audit, DPO sign-off on DPIA &
                                                   €2k DPO)  OpenAI EU ZDR / DPA
Phase 2: Controlled Single-Office   Weeks 3–10     €8,000    8 volunteer Berlin coaches (~200 CVs/mo),
         Pilot (Berlin Hub)                                  Art. 4 AI literacy workshop, Week 3
                                                             stopwatch timing study, weekly LangSmith QA
═══════════════ DECISION GATE: PILOT GO / NO-GO (END OF WEEK 10) ═══════════════
Phase 3: Hardening & Full DE/PL     Weeks 11–14    €8,000    EU Frankfurt PostgreSQL/pgvector, SSO,
         Deployment (40 Coaches)                             30-day auto-purge, Berlin & Warsaw rollout
Phase 4: Commercialisation &        Months 4–12+   Self-     B2B RFP differentiator ("Glass-Box AI
         Product Expansion                         funded    Outplacement"), Use Case 2 (Cover Letters),
                                                             optional candidate-facing portal
```

### Phase-by-Phase Milestones

* **Phase 1 — MVP & Pre-Pilot Readiness (Weeks 1–2):**
  * Finalize Streamlit MVP (`mvp/app.py`) with side-by-side citation verification, cross-border language alerts, and `.docx` export.
  * Complete human-graded 20-JD held-out evaluation (`mvp/eval_20.py`).
  * Execute DPAs with OpenAI (EU Data Residency + Zero Data Retention), Render (Frankfurt), and LangSmith (EU endpoint); secure written DPO sign-off on the short DPIA.
* **Phase 2 — Controlled Berlin Pilot (Weeks 3–10):**
  * **Week 3:** Deliver 2-hour **EU AI Act Art. 4 AI Literacy Workshop** to 8 volunteer Berlin coaches; run a stopwatch timing study on 10 manual vs. 10 AI-assisted sessions to replace the 60-minute estimate with measured internal data.
  * **Weeks 4–7:** Live drafting (~160–200 CVs/month) with weekly 30-minute LangSmith trace & 20% human spot-check audits; mid-pilot prompt and `.docx` template calibration.
  * **Weeks 8–10:** Steady-state measurement with zero prompt hand-holding; compile **Pilot Evaluation Report** for Chleo's Week 10 Go/No-Go decision.
* **Phase 3 — Hardening & Full DE/PL Deployment (Weeks 11–14):**
  * **Weeks 11–12:** Migrate from CSV/MVP sandbox to **EU-hosted PostgreSQL + `pgvector` (Frankfurt)**, integrate SSO with BridgeStep's IT generalist, and enable automated 30-day post-engagement data purge.
  * **Weeks 13–14:** Roll out to all **40 coaches** across Berlin and Warsaw. Onboarding sessions are **co-led by 2 "champion" coaches from the Berlin pilot** so adoption is peer-driven rather than top-down.
* **Phase 4 — Commercialisation & Scale (Months 4–12+):**
  * Package BridgeStep's transparent, EU-compliant AI workflow into corporate outplacement proposals for German and Polish game studios.
  * Evaluate adding **Use Case 2** (*Studio Intelligence & Evidence-Grounded Cover Letter Drafter*) into the same UI and launching a branded, opt-in **Candidate Self-Service Copilot** for high-volume layoff cohorts.

---

## 2. KPIs Per Phase & Pilot -> Full Deployment Go/No-Go Gate

| Phase | Primary KPIs Tracked | Target Threshold | Decision / Action Trigger |
| :--- | :--- | :--- | :--- |
| **Phase 1 (MVP & QA)** | • Held-out citation integrity (deterministic)<br>• Expected gaps & language alerts found (human)<br>• False gaps raised (human)<br>• Unflagged fabricated claims (human) | • 20 / 20 PASS<br>• >= 90%<br>• <= 5% (<= 1)<br>• 0 | **Greenlights Phase 2 Pilot** (alongside DPO sign-off on DPIA & DPAs). |
| **Phase 2 (8-Week Pilot — GO/NO-GO GATE)** | • **Total coach prep & review time**<br>• **Draft usability (minor-edit rate)**<br>• **Factual integrity (spot-check audit)**<br>• **Sustained coach adoption (Weeks 8–10)** | • **<= 25 min / CV** *(>= 60 min saved; floor <= 50 min)*<br>• **>= 85%** minor edits only<br>• **0%** unflagged fabrications reaching candidates<br>• **>= 70%** (at least 6 of 8 pilot coaches weekly) | **ALL FOUR MET = GO** to Phase 3 (€8k rollout).<br>If 1 metric misses narrowly -> 2-week targeted fix.<br>If core trust/time-saving fails -> **NO-GO** (total loss capped at €18k pilot). |
| **Phase 3 (Full DE/PL Rollout)** | • Active coach adoption (Berlin + Warsaw)<br>• Monthly API + hosting OpEx<br>• GDPR Art. 17 deletion SLA<br>• Candidate opt-in rate for AI drafting | • >= 75% (30+ of 40 coaches)<br>• <= €400 / month<br>• <= 5 business days (100%)<br>• >= 80% candidate opt-in | Confirms steady-state ROI (Break-even Month 5; 698.9% 12-mo Base ROI). |
| **Phase 4 (Scale & GTM)** | • Surge-layoff contractor spend avoided<br>• B2B RFP win rate citing transparent AI<br>• Candidate interview invitation rate | • >= €25k/yr contractor savings<br>• +10–15% RFP win-rate lift<br>• Tracked vs. 10% generic baseline | Validates commercial expansion into Use Case 2 & broader DACH/PL tech practices. |

---

## 3. Stakeholder Communication Plan

Because **coach skepticism** ("AI will replace us") and **executive distrust** ("AI is a black box") are the top operational risks (`roi_risk_assessment.md`), communication is structured around radical transparency:

| Stakeholder Group | Core Message | Channel & Cadence | Owner |
| :--- | :--- | :--- | :--- |
| **Chleo (CEO) & Executive Board** | *"Zero black box, capped downside, verifiable ROI."* Every draft is cited, every cent is traced in LangSmith, and Phase 3 spend waits for Week 10 proof. | Bi-weekly 15-min KPI & LangSmith cost snapshot during Pilot; formal Week 10 Go/No-Go briefing. | AI Consulting Lead & Head of Coaching |
| **Career Coaches (Berlin & Warsaw)** | *"We are automating Word formatting, not coaching."* Explicit commitment that KPIs measure **reclaimed coaching time**, never headcount reduction. | Kickoff town hall -> 2-hr Art. 4 workshop (Week 3) -> peer-led champion demos (Week 13) -> Slack/Teams feedback channel. | Head of Coaching + 2 Pilot Champions |
| **Data Protection Officer (DPO) & Legal** | *"Candidate-side only, EU-resident, zero vendor training."* Proactive compliance pack ready before any live data enters the system. | Week 1 DPIA & DPA review workshop; pre-Pilot Week 3 sign-off; quarterly privacy & retention audit. | AI Consulting Lead & IT Generalist |
| **Displaced Candidates (End Beneficiaries)** | *"Your real career history, tailored faster—with your coach and you in full control."* Clear opt-in choice with zero penalty for choosing manual-only coaching. | Plain-language Onboarding Privacy & AI Notice (EN/DE/PL) + coach explanation during intake. | Assigned Career Coaches |
| **B2B Corporate Clients (Game Studio HR)** | *"Faster placements for your departing staff with EU AI Act & GDPR rigor."* | Updated B2B RFP pitch deck & 1-page "Glass-Box AI Governance" datasheet (Phase 4). | Managing Directors / B2B Sales |

---

## 4. Go-To-Market (GTM) & Commercialisation Model

BridgeStep is a service agency, not a SaaS startup—so commercialization follows a **two-stage model**: capture immediate internal margin first, then monetize the capability through B2B outplacement contracts.

### Stage A: Internal Margin & Capacity Engine (Months 1–6 — Primary Value)
* **Economic Mechanism:** Reclaiming ~750–800 coach hours/month across 40 coaches lets BridgeStep absorb sudden game-studio layoff waves (20–50 displaced developers at once) **without hiring expensive €65–€90/hr freelance surge contractors**, while shifting coach time toward higher-impact interview preparation.
* **Pricing Impact:** No immediate price hike to corporate clients; instead, BridgeStep expands gross margin per outplacement seat and improves placement speed—driving B2B contract renewals.

### Stage B: External B2B Differentiator & Packaged Tiers (Months 6–12+)
* **Target Buyers:** VP People / HR Directors and Studio Heads at mid-to-large mobile & PC/console game studios in Germany (Berlin, Hamburg, Munich) and Poland (Warsaw, Krakow, Gdansk, Wroclaw) managing studio restructurings or title cancellations.
* **Primary Channel:** Direct B2B outplacement RFPs, HR-director referrals, and European games-industry HR networks (e.g., *game — Verband der deutschen Games-Branche*, Polish Games Association).
* **Core Differentiator ("Glass-Box EU-Compliant Outplacement"):**
  * Traditional agencies are slow (85 min / 4.6-day CV turnaround).
  * Generic AI-first career startups trigger HR legal red flags (hallucinations, US data transfers, black-box prompts).
  * **BridgeStep occupies the white space:** human career coaches amplified by verifiable, citation-backed, EU-resident AI—explicitly outside EU AI Act High-Risk recruitment territory.
* **Commercial Packaging & Pricing Model:**
  1. **Standard Corporate Outplacement Seat (Bundled — €2,500–€4,500 / displaced employee):** Includes coach-operated Evidence-Grounded CV Tailoring at no extra surcharge, marketed as a guaranteed **48-hour tailored CV SLA** (down from 4.6 days) to win competitive B2B RFPs.
  2. **Rapid-Response Layoff Tier ("Digital-First Cohort" — €750–€1,200 / employee):** A new lower-price B2B tier for junior/mid-level layoff cohorts that studios previously could not afford to place into full 1-on-1 coaching—combining the **Phase 4 Candidate Self-Service Copilot** (with Art. 50 disclosure) plus 2 targeted human coach review sessions.
  3. **Optional Cross-Practice Expansion (Year 2+):** Replicate the exact same architecture into BridgeStep's adjacent DACH/PL tech practices (FinTech, SaaS, E-Commerce) by swapping only the domain prompt vocabulary—requiring near-zero incremental engineering cost.