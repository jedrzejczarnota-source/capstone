# Round 1 Decision Gate — Feedback & Direction Log

**Project:** Capstone — AI Consulting Pitch (Round 1) -> Consulting Package & MVP (Round 2)  
**Round 1 Client & Sector:** *BridgeStep Career Partners* — Medium-sized (~110 employees) Outplacement & Career Coaching Agency (Germany & Poland Mobile Games Practice)  
**Round 1 Primary Use Case:** Evidence-Grounded CV Tailoring Assistant (RAG over candidate's verified prior CVs -> editable `.docx` + source citations + honest skill-gap flags)  
**Status:** Round 1 instructor review received (Provisional score: **79/100** + up to 7 points upon submitting this decision log). **Decision locked: `KEEP`.**

---

## 1. Round 1 Self-Check Before Review

* **What felt strongest:**
  * Clear, realistic CEO persona (Chleo's fear of AI hallucinations maps naturally to a trust-based outplacement agency).
  * Strong "glass-box" proof: working 6-node n8n POC + 10 LangSmith traces (`8.79s` avg latency, `0.0631¢` avg cost per CV).
  * Clean EU AI Act boundary: strictly candidate-side CV drafting, explicitly excluding High-Risk employer-side CV screening/ranking.
* **Open scope questions resolved below:**
  * Narrow Round 2 MVP strictly to **Use Case 1** (Evidence-Grounded CV Tailoring -> `.docx`) rather than diluting build time across Use Case 2 (Cover Letter) or Use Case 3 (Interview Prep Brief).
  * Fold the core value of Use Case 3 (honest missing-requirement visibility) directly into Use Case 1's **Identified Gaps & Language Alert** panel.

---

## 2. Instructor & Peer Feedback Received

### What Landed Well
* **Targeted research & regulatory red lines (18/20):** Specific Germany/Poland games-industry layoff data with named sources; strong EU AI Act red lines keeping the tool strictly candidate-side; three right-sized use cases for a medium-sized agency.
* **Dashboard communication layer (19/25):** Real Tableau dashboard with a clear headline and consistent color story contrasting manual quality/speed against generic AI risk.
* **POC & LangSmith observability (21/25):** Working n8n execution showing draft, citations, gaps, and `Needs Coach Review`; 10 traced LangSmith runs with latency and cost per CV; withholding expected gaps from the LLM so a human can audit results.
* **Cost/timeline realism (14/15):** Sourced German day rates and coach salaries, measured API cost, payback sensitivity with a low-adoption stress test, and concrete pilot Go/No-Go thresholds.

### What Needs Improvement & Action Plan for Round 2
1. **Discipline on synthetic-data claims & source URLs:** Replace overstated phrasing (e.g., *"proves"*) with honest framing (*"illustrates in our synthetic benchmark"*), label all synthetic numbers explicitly, and include clickable URLs for external sources across Round 2 deliverables.
2. **Score the gap evaluation & eliminate false gaps:** Instructor audit of the 10 Round 1 traces showed the AI caught **10/10 expected gaps** but raised **1 false gap** (`JD-08`: flagging *"5+ years in LiveOps"* when Tobias has 7 years). Because a false gap can discourage a qualified candidate from applying, Round 2 will add a strict prompt rule against flagging covered thresholds and report **two human-verified metrics** on a 20-JD held-out set: *Expected Gaps Found* and *False Gaps Raised*.
3. **Side-by-side citation review UX:** Display each generated CV bullet next to its retrieved `[FACT_ID]` source fact in the MVP so coaches can tick through verification quickly—directly supporting the 60-minute time-saving assumption driving the ROI model.
4. **Dedicated cross-border language alert:** Because 63% of modeled DE/PL applications cross borders and language requirements (e.g., native German or Polish) cannot be patched before an interview, surface language mismatches as a distinct warning banner in the MVP.
5. **Fix n8n multi-row batch drop:** Update the n8n POC so multiple incoming JDs process cleanly in sequence rather than dropping rows after `.first()`.
6. **Repository hygiene:** Remove leftover stray files (`capstone_round1_submission_message.md`, `install.ipynb`, `.vscode/`), remove placeholder notes, and fix Markdown image links (no backticks) so screenshots render cleanly.

---

## 3. Formal Decision (`KEEP` or `CHANGE`)

* **Decision:** **`KEEP`**
* **Rationale:**
  * The sector (*Outplacement & Career Coaching for the DE/PL Mobile Games Market*), client profile (*BridgeStep Career Partners*, ~110 employees), and primary use case (*Evidence-Grounded CV Tailoring*) held up strongly under review.
  * The use case directly solves Chleo's "black box" skepticism through verifiable source citations, keeps BridgeStep cleanly outside EU AI Act Annex III High-Risk recruitment territory, and supports a credible internal time-savings ROI model.
* **Locked Round 2 Scope & Evolution:**
  * **Keep & Deepen:** **Use Case 1 — Evidence-Grounded CV Tailoring Assistant** (upgraded with side-by-side citation verification, false-gap guardrails, dedicated cross-border language alerts, and formatted `.docx` export).
  * **Defer to Future Roadmap (Phase 4 / Commercialisation):** **Use Case 2** (Studio Intelligence & Cover Letter Drafter) is moved to the post-rollout roadmap in `strategic_plan.md` so the Round 2 MVP delivers one rock-solid capability end to end.
  * **Deprioritize / Fold In:** **Use Case 3** (standalone Interview Prep Brief) is dropped as a separate product; its honest gap-flagging capability is folded directly into Use Case 1's coach review screen.
  * **Evaluation Standard:** Test the working MVP on a **20-case held-out synthetic JD set** (separate from prompt-tuning examples) and score *Expected Gaps Found*, *False Gaps Raised*, and *Fabricated Claims* manually—without letting an LLM grade itself.