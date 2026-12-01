# No-Code / Low-Code POC Documentation — BridgeStep CV Tailoring (Round 2)

**Workflow File:** `poc/poc_workflow.json` *(loop-free DAG — v3 hardened)*  
**Demo Recording:** `poc/poc_demo_recording.mp4` *(2–5 min end-to-end walkthrough)*  
**Primary Use Case:** Evidence-Grounded CV Tailoring Assistant (Candidate-Side, Human-in-the-Loop)  
**Data Scope:** 100% Synthetic (`data/synthetic_cv_archive.csv` and `data/synthetic_jds.csv`)

---

## 1. Tools & Loop-Free Architecture

| Component | Tool Used | Role in POC |
| :--- | :--- | :--- |
| **Orchestration** | **n8n** (self-hosted / Cloud) | Triggers on new JDs, reads the fact archive once, enforces per-candidate isolation and input validation, calls OpenAI via native item iteration, and writes drafts back for coach QA |
| **Synthetic Fact Store & Queue** | **Google Sheets** (`CV_Archive` + `Applications_Queue`) | Transparent, zero-infrastructure retrieval store so CEO Chleo can visually inspect every verified candidate fact and output row |
| **LLM Engine** | **OpenAI `gpt-4o-mini`** (`temperature: 0.15`, `maxTokens: 1400`, JSON mode) | Drafts tailored CV summaries and bullets grounded strictly in retrieved facts |

```text
[Google Sheets: Applications_Queue (1 or N new JDs)]
        │
        ▼
1. When New JD Added (Google Sheets Trigger — rowAdded)
        │
        ▼
2. Get Verified CV Archive (Google Sheets Read — executeOnce: true)
        │
        ▼
3. Bundle Facts & Guardrails (Code — native JS batching + strict candidate_id isolation)
        │
        ▼
4. Valid Input? (IF node — error_flag == false)
   ├── [TRUE]  ──► 5. Draft Grounded CV (OpenAI gpt-4o-mini, onError: continue)
   │                    │
   │                    ▼
   │               6. Parse & Validate Draft (Code — 1-to-1 pairing + citation check + HITL footer)
   │                    │
   │                    ▼
   │               7. Save Draft for Coach Review (Google Sheets Update by jd_id)
   │
   └── [FALSE] ──► 8. Save Error Status (Google Sheets Update — Coach Action Required)
```

---

## 2. AI Capability Demonstrated & Round 2 Hardening

This hardened 8-node workflow demonstrates five concrete "glass-box" capabilities to a skeptical executive:

1. **Evidence-Grounded Tailoring (Zero Fabrication):** Every generated summary and bullet cites its exact source tag (`[FACT_ID | SOURCE_CV_VERSION]`) drawn strictly from the candidate's verified fact archive.
2. **Deterministic Citation Integrity Check (Programmatic QA):** Rather than trusting the LLM to grade itself, `Parse & Validate Draft` runs a regex check verifying every cited `[FACT_ID]` actually belongs to that candidate's archive. Any unrecognized ID flags the row as `Needs Coach Review (Citation Warning)`.
3. **Anti-False-Gap Rule:** Upgraded from Round 1 review—the system prompt explicitly forbids flagging a requirement as a gap when a verified fact meets or exceeds it (e.g., 7 years of LiveOps experience satisfies a "5+ years" JD requirement).
4. **Cross-Border Language Blocker Alerts:** Unmet language requirements (e.g., *Native German C2* or *Fluent Polish*) are isolated into a dedicated `language_alerts` column and top-of-draft warning banner so coaches can flag unfixable blockers immediately.
5. **Operational Reliability Fixes (from Round 1):**
   * **Loop-Free Multi-Row Batching:** Replaced recursive `SplitInBatches` wiring with a strictly acyclic graph. `Get Verified CV Archive` reads `CV_Archive` once (`executeOnce: true`), and `Bundle Facts & Guardrails` processes 1 or 10+ incoming JDs in a single deterministic pass—eliminating both Round 1's silent row-drop bug and infinite-loop risks.
   * **Strict Per-Candidate Isolation:** Every JD is filtered in JavaScript exclusively against facts matching its exact `candidate_id`, making cross-candidate data leakage structurally impossible.
   * **Graceful Failure Handling:** Missing JD fields or unknown `candidate_id` values bypass OpenAI via `Valid Input?` and write `Error — Coach Action Required` via `Save Error Status`. OpenAI outages or malformed JSON are caught cleanly inside `Parse & Validate Draft` without crashing the batch.

### Observed Performance
* **Single JD:** ~10–12 seconds end to end (~0.06¢–0.08¢ API cost on `gpt-4o-mini`).
* **Full 10-JD Batch:** ~2 minutes total because n8n's OpenAI node executes API calls sequentially across items (roughly 10 items × ~10–12 seconds each).

---

## 3. Limits of the POC vs. Production Architecture

Google Sheets + n8n is ideal for a **discovery POC** because non-technical stakeholders can inspect every row. However, it is **not** production-ready for real client CVs:

| Dimension | Round 2 n8n + Google Sheets POC | Production Target (MVP -> Rollout) |
| :--- | :--- | :--- |
| **Database & Retrieval** | Full-tab Google Sheets read (manual CSV import, no semantic ranking, brittle schema) | **MVP:** Local Python hybrid RAG (deterministic core facts + semantic bullet ranking). **Production:** EU-hosted **PostgreSQL + `pgvector`** (Frankfurt) for strict tenant isolation and hybrid SQL/vector search *(avoids Pinecone's US-only Starter tier)*. |
| **Document Input / Output** | Plain text inside spreadsheet cells | Direct `.docx` / `.pdf` multi-CV upload and formatted **`.docx` export** ready for Microsoft Word. |
| **Coach Review UX** | Reading long text cells in a spreadsheet | Dedicated Streamlit web UI with **side-by-side bullet-to-source verification** for fast tick-through QA. |
| **GDPR & Data Residency** | Synthetic data only; weak RBAC and manual Art. 17 deletion in Sheets | PII-redaction pre-step, EU-region API & signed DPA, role-based access (SSO), and automated 30-day / on-request erasure. |
| **Observability** | Visual n8n execution log only | Full **LangSmith** tracing (latency, token cost, and prompt audit trail on every call). |

---

## 4. How to Reproduce

1. **Prepare Google Sheets:**
   * Open your `BridgeStep_CV_Tailoring_POC` spreadsheet with two tabs: `CV_Archive` (`data/synthetic_cv_archive.csv`) and `Applications_Queue` (`data/synthetic_jds.csv`).
   * Confirm `Applications_Queue` includes the column header **`language_alerts`** (next to `identified_gaps`).
2. **Import Workflow:** In n8n, open **Menu -> Import from File** and select `poc/poc_workflow.json`.
3. **Verify Credentials & Sheet URL:** Confirm your Google Sheets Trigger OAuth2, Google Sheets OAuth2, and OpenAI API credentials are linked, and point all three Sheets nodes to your spreadsheet.
4. **Run End-to-End Test:**
   * Add **2–3 synthetic JD rows** to `Applications_Queue` (recommended mix: one standard DE/PL role, one with a hard language requirement such as `JD-03`, and one intentionally blank JD to demonstrate the error branch).
   * Click **Execute Workflow** (~25–35 seconds for 2–3 rows; ~2 minutes if running all 10 rows).
   * Verify every row updates cleanly with `tailored_cv_draft`, `evidence_citations`, `identified_gaps`, `language_alerts`, `CITATION INTEGRITY CHECK: PASS`, and `coach_review_status = Needs Coach Review`.

---

## 5. 2–5 Minute Demo Recording Script

Use this concise 4-minute structure when recording `poc/poc_demo_recording.mp4` *(load 2–3 test rows in `Applications_Queue` beforehand so live execution completes in ~30 seconds)*:

* **0:00–0:35 — Business Hook & Synthetic Data Notice:** Show `Applications_Queue` and `CV_Archive` in Google Sheets. Recap BridgeStep's bottleneck (85-min manual tailoring vs. 48% error rate illustrated in our synthetic generic-AI benchmark) and confirm all data shown is 100% synthetic.
* **0:35–1:30 — Loop-Free "Glass-Box" Workflow Walkthrough:** Switch to n8n and walk left-to-right across the 8 nodes—highlighting single-read `Get Verified CV Archive`, strict per-candidate isolation in `Bundle Facts & Guardrails`, the `Valid Input?` error branch (`Save Error Status`), anti-false-gap & language-alert prompting in `Draft Grounded CV`, and programmatic citation verification in `Parse & Validate Draft`.
* **1:30–2:20 — Live Execution:** Trigger the workflow on 2–3 rows (including one language-alert role and one intentionally blank JD row). Show the workflow completing cleanly with green checkmarks across both the happy path and error branch.
* **2:20–3:30 — Coach Output Audit in Sheets:** Return to `Applications_Queue`. Zoom in on:
  1. `tailored_cv_draft` (`[FACT_ID | SOURCE_CV_VERSION]` citations, `CITATION INTEGRITY CHECK: PASS`, and `[HUMAN-IN-THE-LOOP NOTICE]`),
  2. `language_alerts` isolating the cross-border language blocker,
  3. `identified_gaps` showing zero fabricated claims, and
  4. The blank row cleanly marked `Error — Coach Action Required` without stopping the batch.
* **3:30–4:00 — Bridge to Round 2 MVP:** Summarize why Google Sheets stops at POC (no `.docx` export, no side-by-side verification UX, not GDPR-ready for real CVs) and transition to the Python/Streamlit MVP.