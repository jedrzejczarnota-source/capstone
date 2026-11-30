# Round 1 Decision Gate — Feedback & Direction Log

**Project:** Capstone — AI Consulting Pitch (Round 1) -> Consulting Package & MVP (Round 2)  
**Round 1 Client & Sector:** *BridgeStep Career Partners* — Medium-sized (~110 employees) Outplacement & Career Coaching Agency (Germany & Poland Mobile Games Practice)  
**Round 1 Primary Use Case:** Evidence-Grounded CV Tailoring Assistant (RAG over candidate's verified prior CVs -> editable `.docx` + source citations + honest skill-gap flags)  
**Status:** *Submitted for Round 1 Instructor Review — Decision pending feedback*

---

## 1. Round 1 Self-Check Before Review

* **What feels strongest:**
  * Clear, realistic CEO persona (Chleo's fear of AI hallucinations maps naturally to a trust-based outplacement agency).
  * Strong "glass-box" proof: working 6-node n8n POC + 10 LangSmith traces (`8.79s` avg latency, `0.0631¢` avg cost per CV).
  * Clean EU AI Act boundary: strictly candidate-side CV drafting, explicitly excluding High-Risk employer-side CV screening/ranking.
* **Open scope questions for Round 2:**
  * Should the Round 2 MVP stay strictly focused on **Use Case 1** (uploading prior `.docx`/`.pdf` CVs -> RAG -> tailored `.docx` with citations & gap panel), or include a lightweight **Use Case 2** tab (public studio news + cover letter draft)?
  * Should **Use Case 3** (*Skills-Gap & Interview Prep Brief*) be formally dropped or folded as a small "Identified Gaps" section inside Use Case 1?

---

## 2. Instructor & Peer Feedback Received

*(Fill in immediately after receiving Round 1 review feedback)*

* **What landed well:**
  * _[Pending review]_
* **What was unclear or felt risky:**
  * _[Pending review]_
* **Suggested scope, industry, or compliance adjustments:**
  * _[Pending review]_

---

## 3. Formal Decision (`KEEP` or `CHANGE`)

* **Decision:** `[ ] KEEP` / `[ ] CHANGE` *(mark one after review)*
* **Rationale:**
  * _[Document why we are keeping the current sector/use case—e.g., narrowing from 3 use cases to Use Case 1 (+ optional Use Case 2)—or what changed if pivoting.]_
* **Locked Round 2 MVP Scope:**
  * _[Confirm the single end-to-end AI capability to build and test on 20 held-out synthetic JDs in Round 2.]_