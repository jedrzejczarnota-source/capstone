# AI Use Case Proposals for BridgeStep Career Partners

**Client Profile:** *BridgeStep Career Partners* — Medium-sized Outplacement & Career Coaching Consultancy (~110 employees, ~60 coaches, Berlin & Warsaw)  
**Target Practice:** Mobile Games & Digital Entertainment (Germany, Poland, and cross-border English-speaking EU hubs)

---

## 1. Proposed Use Cases (3 High-Fit Candidates)

### Use Case 1: Evidence-Grounded CV Tailoring Assistant (RAG → `.docx`) *(Primary Round 1 POC & MVP Target)*
* **Problem Solved:** Displaced mobile games specialists typically arrive with **3–6 fragmented CV versions** (e.g., *LiveOps Manager*, *Product Manager*, *Producer*). Manually combing through those files to match a specific studio job description takes coaches **~85 minutes** and delays submissions by **~4.6 days**. Meanwhile, unverified generic AI tools hallucinate skills or metrics in **48%** of drafts.
* **How It Works:**
  1. The coach uploads a candidate’s verified prior CV versions into an isolated, per-candidate **RAG knowledge base** (chunked by role, achievement, game title, and tool/engine).
  2. The coach pastes or uploads a target **Job Description (JD)**.
  3. The system retrieves *only* the candidate’s verified achievements most relevant to the JD, maps them transparently with source citations (`[Source: CV_PM_2025.docx]`), and generates a clean, editable **`.docx` tailored CV**.
  4. The coach and candidate review, tweak, and approve the document before applying.
* **Expected Impact:** Cuts drafting time by **~65–70%** (from ~85 min to ~20–25 min), maintains **80%+ JD skill alignment**, and eliminates fabricated claims via RAG grounding + LangSmith traceability.
* **Human-in-the-Loop & Compliance:** Strictly candidate-side decision support (not EU AI Act High-Risk). Human coach approves every `.docx`. PII masked before external LLM calls.

---

### Use Case 2: Studio Intelligence & Cover Letter Drafter *(Complementary Phase 2 Extension)*
* **Problem Solved:** Candidates applying across borders (e.g., Warsaw → Berlin, Hamburg, Helsinki, or Stockholm) often send generic cover letters because researching each studio’s recent mobile titles, monetization model, live-ops updates, and news takes an extra **25–40 minutes** per application.
* **How It Works:**
  1. Given a target studio name and JD, an automated workflow fetches recent public studio updates (company website, recent game launches, industry news summaries) with source URLs and dates.
  2. Combining those verified studio highlights with the candidate’s **RAG achievement profile** from Use Case 1, the LLM drafts a concise, English-language **cover letter** (`.docx`) connecting the candidate’s real past results to the studio’s current priorities.
  3. The coach verifies the cited studio facts and refines the personal tone with the candidate.
* **Expected Impact:** Saves **~20–30 minutes** per application, raises application personalization for cross-border EU roles, and reuses the exact same RAG database built in Use Case 1.
* **Human-in-the-Loop & Compliance:** Every studio fact includes a clickable source link; coach verifies currency before sending.

---

### Use Case 3: Honest Skills-Gap & Interview Prep Brief *(Exploratory — Candidate for Decision Gate)*
* **Problem Solved:** When a candidate’s background matches 75% of a JD, generic AI tools either invent the missing 25% or ignore the gap—leaving the candidate unprepared when a Berlin or Warsaw hiring manager probes that weakness in an interview.
* **How It Works:**
  1. Compares the target JD’s mandatory requirements against the candidate’s retrieved RAG evidence.
  2. Produces a short **Coach Briefing Sheet**: (a) *Verified Matches*, (b) *Unmatched JD Requirements* (explicitly kept *out* of the CV), and (c) *5 Targeted Interview Questions* with strategies for framing transferable mobile-games experience.
* **Expected Impact:** Improves coach session quality and directly reinforces BridgeStep’s "zero-fabrication" brand promise.
* **Scope Note:** Easy to test conceptually in Round 1 and either fold into a single tab later or **deliberately deprioritize at the Round 1 Decision Gate** so the Round 2 MVP remains laser-focused on end-to-end CV tailoring.

---

## 2. Why These Three Use Cases Fit a Medium-Sized Company (~110 Employees)

| Medium-Company Constraint | How These Use Cases Respect It |
| :--- | :--- |
| **Limited IT Headcount (1–2 IT generalists)** | Built on lightweight, modular tools (n8n, Python/Streamlit, managed LLM APIs, LangSmith)—no heavy custom ERP/CRM replatforming or dedicated ML engineering team required. |
| **Modest Pilot Budget** | Pilot runs on low-cost API usage (pennies per tailored CV) and low/free-tier hosting before committing to full rollout across all ~60 coaches. |
| **Workflow Continuity** | Outputs standard **`.docx` files** that plug straight into how coaches and job seekers already work—minimal retraining friction. |
| **Reputation & GDPR Sensitivity** | Narrow, candidate-side scope with mandatory human sign-off keeps compliance manageable while directly solving Chleo’s "black box" fear. |
| **Future Commercial Path** | Starts as an internal productivity tool with clear cost-saving ROI, and naturally evolves into a client-facing self-service portal in Round 2’s Go-To-Market plan. |

---

## 3. Prioritization & Round 1 POC Recommendation

| Use Case | Business Value | Implementation Effort | Transparency / Trust Fit | Round 1 Role |
| :--- | :---: | :---: | :---: | :--- |
| **1. Evidence-Grounded CV Tailoring (RAG → `.docx`)** | **High** | **Medium** | **Very High** (source citations + LangSmith) | **Build in n8n POC + LangSmith** |
| **2. Studio Intelligence & Cover Letter Drafter** | Medium–High | Low–Medium | High (linked news sources) | Document & propose as Phase 1b / Round 2 tab |
| **3. Skills-Gap & Interview Prep Brief** | Medium | Low | High (explicit non-fabrication) | Propose; validate priority at Decision Gate |

**Recommendation for Chleo:** Start the proof of concept exclusively with **Use Case 1 (Evidence-Grounded CV Tailoring)**. It targets the largest daily time sink (~85 min/CV), directly answers the 48% generic-AI error problem shown on the dashboard, and proves—via LangSmith traces—that every word, second, and cent of AI usage can be inspected.