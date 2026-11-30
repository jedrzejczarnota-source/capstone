# Implementation Timeline & Pilot Roadmap (Requirement 7)

**Client:** *BridgeStep Career Partners* (~110 employees; Berlin & Warsaw)  
**Scope:** Staged delivery of **Use Case 1 (Evidence-Grounded CV Tailoring Assistant)** from Prototype -> Controlled Pilot -> Full Rollout  
**Total Duration to Full Rollout:** **14 Weeks** (following a deliberate "prove it small before scaling" structure to eliminate Chleo's black-box risk)

---

## 1. Roadmap Overview

```text
PHASE                         W1  W2  W3  W4  W5  W6  W7  W8  W9  W10 W11 W12 W13 W14
─────────────────────────────────────────────────────────────────────────────────────
Phase 1: Prototype & MVP     [██████]
  (.docx export + 20-JD QA)
Phase 2: 8-Week Pilot                [███████████████████████████████]
  (8 Berlin coaches, 1 office)
  ├─ Art. 4 AI Literacy              [██]
  ├─ Weekly LangSmith Audits             [███████████████████████████]
  └─ Mid-Pilot Tuning                                [████]
GATE: Pilot Go / No-Go                                                ◆ (End of W10)
Phase 3: Hardening & Rollout                                          [██████████████]
  (GDPR/SSO + Berlin & Warsaw)
```

*Note: Round 1 discovery, synthetic Tableau analysis, n8n POC, and 10-run LangSmith baseline are completed as **Phase 0 (Pre-Kickoff)**.*

---

## 2. Detailed Phase Breakdown

### Phase 1: Working MVP & Guardrail Build (Weeks 1–2 · 10 Consultant Days)
**Objective:** Upgrade the Round 1 n8n + Google Sheets POC into a secure, clickable, single-purpose MVP that coaches can actually use without touching spreadsheets.

* **Key Deliverables:**
  * Lightweight web interface (Python + Streamlit/FastAPI) where a coach uploads 3–6 prior `.docx`/`.pdf` CVs for one candidate and pastes a target Job Description.
  * Per-candidate RAG retrieval index with inline `[FACT_ID | SOURCE_CV]` citations and a dedicated **Unmatched Requirements (Gaps)** panel.
  * Formatted **`.docx` export** matching BridgeStep's clean agency resume template (editable in Microsoft Word).
  * Mandatory PII-masking step (stripping name, phone, email, and home address before external LLM calls) + graceful error handling (API timeout, empty upload, unreadable PDF).
  * **Held-out QA test:** Run 20 unseen synthetic JDs through the MVP with LangSmith tracing and manual human audit (target: 0 unflagged fabrications).
* **Exit Gate (End of Week 2):** Live walkthrough with Chleo, the Head of Coaching, and the DPO using synthetic data; written sign-off to enter the controlled pilot.

---

### Phase 2: Controlled Pilot — Single Office (Weeks 3–10 · 8 Weeks · 10 Consultant Days Spread)
**Objective:** Test real-world time savings, accuracy, and coach trust in a low-risk ring-fenced environment before spending money on company-wide rollout.

* **Pilot Scope:** **8 volunteer career coaches** in the **Berlin** office (~200 tailored CVs/month), handling English-language mobile games applications.
* **Week 3 — Compliance & EU AI Act Art. 4 Onboarding:**
  * Finalize OpenAI/EU-region Data Processing Addendum (DPA), candidate opt-in consent notice, and short GDPR DPIA.
  * Deliver a **2-hour EU AI Act Art. 4 AI Literacy Workshop** so every pilot coach understands how RAG works, how to inspect citations, how to spot subtle LLM hallucinations, and why final sign-off stays 100% human.
* **Weeks 4–6 — Live Assisted Usage & Timing Baseline:**
  * Coaches generate `.docx` drafts via the MVP, log actual prep + review minutes, and rate every draft (*Minor edits / Major edits / Rejected*).
  * Weekly 30-minute review of LangSmith traces (latency, token spend, flagged gaps, and any hallucination catches).
* **Weeks 6–7 — Mid-Pilot Calibration:**
  * Refine prompt phrasing, `.docx` layout templates, and mobile-games terminology (e.g., LiveOps, Unity/C#, UA/ROAS) based on coach feedback.
* **Weeks 8–10 — Steady-State Evaluation:**
  * Measure steady-state metrics against objective Go/No-Go criteria (no more prompt hand-holding).
  * Compile the **Pilot Evaluation Report** for Chleo with actual measured time savings, coach NPS, error audit log, and updated 12/36-month ROI.

---

### Decision Gate: Pilot Go / No-Go Review (End of Week 10)
BridgeStep advances to Phase 3 **only if** the 8-week pilot meets all four objective thresholds:

| Pilot Success Metric | Target Threshold for "GO" | Measurement Method |
| :--- | :--- | :--- |
| **Total Coach Prep & Review Time** | **<= 25 minutes / tailored CV** *(>= 60 min saved vs. 85-min baseline)* | Coach time logs + LangSmith timestamps |
| **Draft Usability** | **>= 85% of drafts** require only minor edits | Coach rating tag on every exported `.docx` |
| **Factual Integrity (Anti-Hallucination)** | **0% unflagged fabrications** reaching a candidate; **<= 3% minor factual flags** caught during coach QA | Human spot-check audit of 20% of pilot drafts |
| **Coach Adoption** | **>= 70% of pilot coaches** (6 of 8) actively using the tool weekly in Weeks 8–10 | MVP usage & LangSmith project logs |

*If thresholds are missed, BridgeStep either runs a targeted 2-week prompt/UX fix or pauses the project with total risk capped at the €16,000 pilot budget.*

---

### Phase 3: Hardening & Full DE/PL Rollout (Weeks 11–14 · 4 Weeks · 10 Consultant Days)
**Objective:** Scale cleanly across all **~40 coaches** in the Berlin and Warsaw mobile-games practices.

* **Weeks 11–12 — Production & Security Hardening:**
  * Connect BridgeStep SSO / role-based access control with the internal IT generalist.
  * Upgrade hosting to EU-region production tier (Render Frankfurt + n8n Pro + LangSmith Plus) and enforce automated data-retention deletion (e.g., auto-purge uploaded CVs after 30 days or upon candidate request).
* **Weeks 13–14 — Cross-Office Rollout & Handover:**
  * Run two Art. 4 AI Literacy & onboarding sessions for the remaining Berlin and Warsaw coaches (co-led by 2 "champion" coaches from the Week 3–10 pilot so adoption comes from peers, not top-down mandate).
  * Deliver operations runbook, LangSmith monthly cost/error monitoring checklist, and formal handover to BridgeStep's IT generalist and Coaching Leads.

---

### Phase 4: Optional Commercial Expansion (Months 4–6+ · Out of Initial Budget)
Once Use Case 1 is embedded in daily operations, BridgeStep can evaluate two high-leverage extensions (detailed in Round 2's Strategic Deployment Plan):
1. **Use Case 2 — Studio Intelligence & Cover Letter Drafter:** Adds timestamped public studio news + RAG-grounded cover letters (`.docx`) into the same UI.
2. **Branded Self-Service Client Portal (GTM):** Offers corporate outplacement clients a controlled, candidate-facing tier ("BridgeStep CV Copilot") as a value-add differentiator in B2B RFPs.

---

## 3. Roles, Dependencies & Schedule Risks

| Dependency / Risk | Owner | Impact if Delayed | Mitigation |
| :--- | :--- | :--- | :--- |
| **GDPR DPA & Candidate Consent Sign-Off** | BridgeStep DPO / Legal | Blocks Week 3 transition from synthetic data to real client CVs | Start legal review in Week 1 using our drafted DPIA & PII-masking spec; keep Weeks 1–2 100% synthetic. |
| **IT Generalist Bandwidth (SSO & Cloud Setup)** | BridgeStep IT | Delays Phase 3 rollout (Weeks 11–12) | Keep Weeks 1–10 completely decoupled from legacy CRM/ERP systems; require only ~3–5 IT days total. |
| **Coach Skepticism ("AI Replaces Us")** | Head of Coaching + Chleo | Drops adoption below the 70% Go threshold | Recruit 8 enthusiastic volunteers first; frame KPIs around *more coaching time*, never headcount cuts; turn pilot coaches into peer trainers. |
| **API Outage or Rate Limits** | AI Consultant / IT | Temporary drafting interruption | Build clear error messages and a 1-click model fallback (e.g., Anthropic Claude or Azure OpenAI) in the MVP. |