# Round 1 Decision Gate — Feedback & Direction Log

**Project:** Capstone — AI Consulting Pitch (Round 1) -> Consulting Package & MVP (Round 2)  
**Round 1 Client & Sector:** *BridgeStep Career Partners* — Medium-sized (~110 employees) Outplacement & Career Coaching Agency (Germany & Poland Mobile Games Practice)  
**Round 1 Primary Use Case:** Evidence-Grounded CV Tailoring Assistant (RAG over candidate's verified prior CVs -> editable `.docx` + source citations + honest skill-gap flags)  
**Status:** Submitted for Round 1 instructor review; awaiting feedback.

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

Instructor feedback has not yet been received. This section will be updated after the review.

---

## 3. Formal Decision (`KEEP` or `CHANGE`)

* **Decision:** Pending instructor feedback.
* **Rationale:** The sector and use-case decision will be recorded after the review.
* **Locked Round 2 MVP Scope:** The leading option is an evidence-grounded CV tailoring workflow tested on 20 held-out synthetic JDs; the final scope will follow the review.
