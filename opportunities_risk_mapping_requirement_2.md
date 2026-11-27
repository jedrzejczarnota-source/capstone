# Opportunity & Risk Mapping: AI in Outplacement & Career Coaching

**Client:** *BridgeStep Career Partners* (Medium-sized agency, ~110 employees, Berlin & Warsaw)  
**Context:** Supporting displaced mobile games professionals across the English-speaking Germany–Poland–EU hiring market  
**Core Design Principle:** Human-in-the-loop, **candidate-side** assistance only—never an opaque "black box."

---

## 1. Strategic Opportunity & Risk Pairing

Every efficiency gain in career coaching carries a specific trust, accuracy, or compliance risk. Addressing both side by side ensures Chleo sees a balanced, realistic business case rather than AI hype.

| Opportunity (Where AI Helps) | Concrete Business Impact | Paired Risk (Where AI Could Hurt) | Practical Mitigation |
| :--- | :--- | :--- | :--- |
| **1. Evidence-grounded CV tailoring (RAG)** | Cuts manual tailoring from **~85 min** to **~20–25 min** and turnaround from **4.6 days** to **<24 hours**, letting coaches handle layoff surges without burning out. | **Hallucinated credentials (Technical / Reputational):** Generic LLMs invent engines (e.g., Unreal C++), job titles, or inflated LiveOps KPIs—observed in **48%** of unverified AI drafts in our benchmark data. | Retrieve strictly from the candidate’s verified prior CVs (RAG) with inline source citations (`[CV_v2, bullet 4]`), zero-invention system prompts, and mandatory coach sign-off. |
| **2. Faster studio research & cover letters** | Automates gathering recent mobile game launches, studio news, and role priorities across DE/PL/Nordics so every application feels bespoke. | **Stale or inaccurate company claims:** Outdated funding, layoff, or live-game news can embarrass a candidate in front of a hiring studio. | Timestamp and link every retrieved news snippet so the coach verifies sources before exporting. |
| **3. Consistent cross-office quality (Berlin & Warsaw)** | Brings mid-level coaches up to senior-coach structuring and keyword alignment (~80%+ JD skill match vs. ~34% for generic CVs). | **Automation bias / rubber-stamping (Operational):** Overworked coaches stop critically checking AI drafts, letting subtle errors slip to recruiters. | Design the UI around side-by-side diff review (source CV vs. tailored draft), require explicit checkbox approval, and run periodic quality spot-checks. |
| **4. Reclaiming human coaching hours** | Shifts coach time from Word formatting and copy-pasting to high-value empathy, mock interviews, and salary/relocation coaching. | **Staff resistance ("AI is replacing us"):** Career coaches fear automation threatens their craft and client relationships. | Frame and govern the tool strictly as a *drafting assistant*; involve 5–8 coaches early in the pilot and measure success by *more coaching time*, not headcount cuts. |
| **5. Scalable B2B/B2C service growth** | Enables BridgeStep to win larger corporate outplacement retainers during studio restructurings and later offer a branded client self-service tier. | **Personal data exposure (GDPR):** CVs contain sensitive personal data (contact info, employment history, gaps, location) sent to external LLM APIs. | Use EU-hosted/zero-data-retention API endpoints with a signed DPA, strip direct PII (name, phone, address) before LLM calls, enforce short retention, and capture explicit candidate consent. |
| **6. Honest skills-gap visibility** | Flags exact JD requirements missing from a candidate’s history so coaches prepare honest interview narratives. | **Homogenized / "AI-sounding" CVs (Market):** Recruiters at Berlin/Warsaw studios recognize generic ChatGPT phrasing and reject candidates. | Preserve the candidate’s authentic phrasing retrieved from their own prior CVs rather than rewriting from scratch; maintain an agency tone guide. |

---

## 2. Explicit Red Lines: What We Avoid on Purpose

To keep Chleo’s company legally safe, ethically sound, and out of **EU AI Act High-Risk** territory, BridgeStep will **explicitly exclude** the following capabilities:

1. **No Employer-Side CV Screening, Ranking, or Hiring Decisions:**  
   Under **Annex III of the EU AI Act**, AI systems used for recruitment, filtering applications, or evaluating candidates for employers are classified as **High-Risk** (triggering heavy conformity assessments, audits, and liability). BridgeStep’s tools sit **strictly on the candidate’s side**—helping job seekers articulate their own verified experience.
2. **No Autonomous Application Submission ("Auto-Apply"):**  
   No CV or cover letter is ever emailed or submitted to a studio without explicit human review and approval by the coach and/or candidate.
3. **No Fabricated Skill Padding ("Keyword Stuffing"):**  
   The system must never insert a required JD skill that is absent from the candidate’s verified prior CVs. Missing skills are surfaced in a separate *gap note*, never silently added to the CV.
4. **No Profiling of Protected Characteristics or Emotional State:**  
   Displaced workers are often under financial and emotional stress. The system will never infer psychological vulnerability, age, gender, or salary desperation from CVs or coaching notes.

---

## 3. Addressing Chleo’s Core Concern: Turning the "Black Box" Into a Glass Box

Chleo’s skepticism is a strength in a trust-based consultancy. Every risk above is controlled through **four concrete transparency mechanisms** showcased in Round 1 and Round 2:

* **Source Traceability (RAG):** Every bullet in a tailored `.docx` CV traces back to the exact prior CV file and achievement it came from.
* **Observability (LangSmith):** Every AI call logs exact input, retrieved evidence, output, latency (seconds), and cost (cents)—nothing happens invisibly.
* **Human-in-the-Loop Gate:** The AI outputs an editable `.docx` draft, never a locked final submission.
* **AI Literacy (EU AI Act Art. 4):** Coaches receive concise onboarding on how RAG works, where LLMs fail, and how to spot subtle hallucinations before using the tool with clients.