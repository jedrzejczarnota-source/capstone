# Use Case Definition — Evidence-Grounded CV Tailoring Assistant

**Client:** *BridgeStep Career Partners* (fictional benchmark)  
**Document Owner:** AI Consulting Team (Round 2 Consulting Package)  
**Primary Use Case:** Evidence-Grounded CV Tailoring Assistant ("Glass-Box RAG" -> Editable `.docx`)  
**System Classification:** Human-in-the-Loop Decision Support / Drafting Assistant (Candidate-Side Only)

---

## 1. Business Problem Statement

Displaced mobile games professionals in Germany and Poland face a highly competitive, English-first cross-border hiring market. Most candidates arrive at an outplacement agency with **3 to 6 fragmented CV versions** tailored to different past tracks (e.g., *LiveOps Manager*, *Product Manager*, *Producer*, *Game Designer*).

To pass studio screening, each application must be tailored to a specific Job Description (JD):
* **Generic CVs underperform:** In our synthetic 90-application operational model (`data/mobile_games_outplacement_synthetic.csv`), generic master CVs illustrate only a **10.0%** interview invitation rate (44.0% average JD keyword match) compared to **37.0%** for manual coach-tailored CVs (83.5% keyword match).
* **Manual tailoring does not scale:** Manually cross-referencing multiple prior CVs against a new JD, rewriting bullets in Microsoft Word, and aligning tone consumes an estimated **85 minutes per application** (~4.6-day turnaround). During studio layoff surges, coaches cannot tailor every outgoing application.
* **Off-the-shelf "black-box" AI creates unacceptable reputational risk:** Unverified generic LLM prompts cut drafting time to ~20 minutes, but our synthetic benchmark illustrates factual errors or fabricated skills in **47.8%** of drafts—precisely the "black box" risk that makes CEO Chleo refuse to adopt generic AI tools.

**Core Problem:** BridgeStep needs a transparent, verifiable way to cut CV tailoring effort by ~60–70% **without** fabricating candidate credentials, missing hard cross-border language blockers, or removing career coaches from final sign-off.

---

## 2. Company Profile

| Attribute | Current State |
| :--- | :--- |
| **Company Name** | *BridgeStep Career Partners* (fictional benchmark) |
| **Industry & Niche** | B2B-funded Outplacement & Career Transition Coaching — Mobile & Digital Games Practice |
| **Company Size** | Medium (~110 employees total; ~60 career coaches; **~40 coaches** in the active DE/PL games practice) |
| **Locations** | Berlin (Germany) & Warsaw (Poland), serving cross-border EU English-speaking hiring hubs |
| **IT & Data Maturity** | 1–2 internal IT generalists; Microsoft 365 / Word-centric workflows; no dedicated ML engineering team; no prior production AI deployments |
| **Executive Posture** | CEO (Chleo) is skeptical of AI due to lack of transparency, hallucination risk, and GDPR liability around candidate CVs |

---

## 3. Proposed AI Solution & System Type

### System Type
**Candidate-side, human-in-the-loop Retrieval-Augmented Generation (RAG) drafting assistant.**  
It is strictly a **decision-support and document-drafting tool** operated by BridgeStep career coaches—never an autonomous decision-maker and never an employer-side hiring or screening system.

### End-to-End Functional Workflow
1. **Verified Fact Ingestion:** The coach loads a candidate's verified prior CV archive (structured facts tagged with `[FACT_ID | SOURCE_CV_VERSION]`). Direct PII (name, email, phone, address) is stripped or isolated before external LLM calls in production.
2. **Job Description Intake:** The coach pastes or selects a target mobile-gaming JD (company, role, country, requirements).
3. **Grounded Retrieval & Drafting:** The LLM (`gpt-4o-mini`, low temperature `0.2`, strict JSON schema) selects and adapts *only* verified candidate facts relevant to the JD, attaching an inline `[FACT_ID | SOURCE_CV_VERSION]` citation to every generated bullet.
4. **Honest Gap & Cross-Border Language Guardrails:**
   * **Strict No-False-Gap Rule:** Requirements *not* supported by the candidate's archive are isolated in an **Identified Gaps** panel rather than invented. The prompt explicitly prohibits flagging a gap when a verified fact meets or exceeds a numeric threshold (e.g., 7 years of experience vs. "5+ years required").
   * **Dedicated Language-Requirement Alert:** Because ~63% of modeled DE/PL applications cross borders and fluency requirements (e.g., native German or Polish) cannot be fixed before an interview, unmet language requirements trigger a prominent warning banner.
5. **Side-by-Side Coach Verification & `.docx` Export:** The Streamlit MVP displays each drafted bullet **side by side with its retrieved source fact** so the coach can tick through verification rapidly, edit wording, and export a clean, editable Microsoft Word (`.docx`) CV draft.
6. **Full Observability:** Every LLM call is logged in **LangSmith** (input facts, output JSON, latency in seconds, cost in cents) so Chleo and coaching leads can audit any draft on demand.

---

## 4. Key Stakeholders & Interests

| Stakeholder | Role in Workflow | Primary Interest / Concern | How This Solution Addresses It |
| :--- | :--- | :--- | :--- |
| **Chleo (CEO)** | Executive sponsor & budget owner | Protecting agency reputation; proving AI is not a black box; predictable ROI | Inline citations, LangSmith cost/trace visibility, staged 8-week pilot with objective Go/No-Go gates |
| **Career Coaches (~40 in practice)** | Primary daily users & human-in-the-loop reviewers | Reducing tedious Word formatting without feeling replaced or spending 45 min fixing bad AI drafts | Side-by-side source verification for fast QA; editable `.docx` export; KPIs tied to *more coaching time*, not headcount cuts |
| **Head of Coaching / Team Leads** | Pilot owner & quality auditor | Consistent CV quality across Berlin & Warsaw; zero fabricated claims reaching studios | Standardized evidence-grounded output; weekly LangSmith & human spot-check audits |
| **Data Protection Officer (DPO) / Legal** | Compliance & privacy gatekeeper | GDPR compliance for candidate CVs; avoiding EU AI Act High-Risk classification | Candidate-side boundary (not Annex III High-Risk); PII masking; EU-region DPA & short retention; Art. 4 AI literacy training |
| **Displaced Candidates (Clients)** | Beneficiaries & final approvers | Faster, higher-quality applications without embarrassing inaccuracies or wasted effort on language-blocked roles | Authentic voice grounded in their own prior CVs; upfront language-blocker alert; mandatory candidate/coach review |
| **Internal IT Generalist** | Technical operations | Low maintenance overhead; no complex ERP/CRM rebuild | Lightweight Python/Streamlit + managed API stack; clean error handling and simple runbook |

---

## 5. Measurable Success Criteria

To move from the 8-week Berlin pilot (8 coaches, ~200 CVs/month) to full DE/PL rollout, the solution must meet **all four** measurable outcomes:

| # | Metric | Target Threshold | How It Is Measured |
| :---: | :--- | :--- | :--- |
| **1** | **Coach Prep & Review Time** | **<= 25 minutes** per tailored CV *(saving >= 60 min vs. the 85-min manual baseline; conservative floor: <= 50 min / >= 35 min saved)* | Stopwatch timing study in Pilot Week 3 + coach time logs |
| **2** | **Draft Usability (Low-Edit Rate)** | **>= 85%** of exported `.docx` drafts require only minor wording edits before candidate approval | Mandatory coach rating tag (`Minor edits` / `Major edits` / `Rejected`) on each export |
| **3** | **Factual Integrity & Gap Accuracy** | **0%** unflagged fabricated claims reaching candidates; **>= 90%** expected-gap recall and **<= 5%** false-gap rate | Human audit of 20 held-out synthetic test JDs (pre-pilot) + 20% weekly human spot-checks during pilot |
| **4** | **Sustained Coach Adoption** | **>= 70%** of pilot coaches (at least 6 of 8) actively using the tool weekly in Pilot Weeks 8–10 | MVP usage logs & LangSmith trace volume |

---

## 6. Out-of-Scope Boundaries (Explicit Red Lines)

Saying clearly what the AI will **not** do builds trust with Chleo, coaches, and regulators:

1. **No Employer-Side CV Screening, Ranking, or Hiring Evaluation:** Strictly excluded to remain outside **EU AI Act Annex III High-Risk** recruitment systems. BridgeStep serves candidates, never hiring-side filtering.
2. **No Autonomous Application Submission ("Auto-Apply"):** The system never emails recruiters or submits forms to job boards. Every `.docx` requires human coach and candidate sign-off.
3. **No Skill Fabrication or "Keyword Stuffing":** The AI may never insert an unverified tool, game engine, title, or metric to boost ATS scores. Missing requirements go strictly to the gap panel.
4. **No Salary Negotiation, Relocation Legal Advice, or Psychological Profiling:** Coaching judgment on compensation, visas, or candidate wellbeing remains 100% human.
5. **No Cover Letter / Studio News Automation or Standalone Interview Prep in Round 2 MVP:** Deferred to Phase 4 (`strategic_plan.md`) to keep the MVP narrow, reliable, and thoroughly tested.

---

## 7. Evolution From Round 1

Following Round 1 instructor review (**79/100 provisional** + decision gate) and our formal **`KEEP`** decision in `feedback/round1_decision.md`, the use case evolved in four deliberate ways:

* **Narrowed Focus (3 Use Cases -> 1 Core MVP Capability):** Dropped Use Case 3 (standalone Interview Prep Brief) and deferred Use Case 2 (Studio Intelligence & Cover Letter Drafter) to the post-rollout roadmap so Round 2 delivers one end-to-end working capability rather than half-wired screens.
* **Added False-Gap Protection & Two-Metric Human Evaluation:** Round 1's manual trace audit caught 10/10 expected gaps but exposed 1 false gap (`JD-08`: flagging "5+ years LiveOps" despite 7 verified years). Round 2 adds an explicit prompt rule against false gaps and evaluates both *Expected Gaps Found* and *False Gaps Raised* across a held-out 20-JD test set.
* **Upgraded Coach Review UX:** Added side-by-side bullet-to-source verification in the MVP to make the 25-minute review target operationally realistic.
* **Elevated Cross-Border Language Alerts:** Promoted unmet language requirements (e.g., native German/Polish) into a dedicated warning banner to reflect the 63% cross-border DE/PL application corridor.