# n8n Proof of Concept Documentation — Evidence-Grounded CV Tailoring

**Project:** BridgeStep Career Partners — AI Consulting Pitch (Round 1)  
**Target Use Case:** Use Case 1 — Evidence-Grounded CV Tailoring Assistant (RAG → Structured Draft)  
**Workflow File:** `n8n/workflow.json`  
**Data Sources (100% Synthetic):** `data/synthetic_cv_archive.csv` (`CV_Archive` tab) & `data/synthetic_jds.csv` (`Applications_Queue` tab)

---

## 1. Purpose & "Glass-Box" Design

This Proof of Concept demonstrates to Chleo (CEO) that AI does **not** have to operate as an untrustworthy black box. Instead of asking a generic chatbot to invent a resume from scratch—which produced factual errors in **48%** of benchmarked drafts—this lightweight workflow enforces three transparency guardrails:

1. **Retrieval Before Generation:** The workflow pulls *only* the specific candidate's pre-verified career facts from `CV_Archive` before calling the LLM.
2. **Inline Evidence Citations & Honest Gap Flags:** Every generated CV bullet must cite its source `[FACT_ID | SOURCE_CV_VERSION]`. Missing job-description requirements are isolated in a separate `identified_gaps` column rather than fabricated.
3. **Mandatory Human-in-the-Loop Gate:** The workflow never emails a studio or publishes a final document. It writes a draft back to the coach's queue marked `Needs Coach Review` with an explicit human-approval footer.

---

## 2. End-to-End Architecture

```text
[Google Sheets: Applications_Queue]
        │  (New JD row added)
        ▼
1. When New JD Added (Google Sheets Trigger)
        │
        ▼
2. Get Verified CV Facts (Google Sheets Read — filters CV_Archive by candidate_id)
        │
        ▼
3. Bundle Facts & Guardrails (Code Node — consolidates 15–16 rows into 1 grounded prompt)
        │
        ▼
4. Draft Grounded CV (OpenAI — gpt-4o-mini, temp 0.2, strict JSON mode)
        │
        ▼
5. Parse & Validate Draft (Code Node — safe JSON parse + Human-in-the-Loop footer)
        │
        ▼
6. Save Draft for Coach Review (Google Sheets Update — matches jd_id in Applications_Queue)
```

---

## 3. Node-by-Node Breakdown

| # | Node Name | Node Type | Input | Core Function & Guardrails | Output |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **When New JD Added** | `googleSheetsTrigger` (v1) | New row in `Applications_Queue` | Polls every minute for `rowAdded` events containing `jd_id`, `candidate_id`, `company_name`, `role_title`, and `job_description`. | Single JD JSON item |
| **2** | **Get Verified CV Facts** | `googleSheets` — Read (v4.5) | `candidate_id` from Node 1 | Queries `CV_Archive` filtered strictly by `candidate_id`, isolating one candidate's verified bullet archive (15–16 rows across 3–4 prior CV versions). | Array of verified fact rows |
| **3** | **Bundle Facts & Guardrails** | `code` — JavaScript (v2, `runOnceForAllItems`) | Trigger JD + array of CV fact rows | Solves n8n's per-item fan-out by bundling all retrieved facts into **one** consolidated prompt. Formats every fact with `[fact_id \| source_cv_version]` tags. Flags missing JDs or empty candidate archives before calling OpenAI. | 1 consolidated prompt payload + metadata |
| **4** | **Draft Grounded CV (OpenAI)** | `@n8n/n8n-nodes-langchain.openAi` (v1.8) | Consolidated prompt | Calls **`gpt-4o-mini`** (`temperature: 0.2`, `maxTokens: 1200`, `jsonOutput: true`) with an anti-hallucination system prompt requiring exact source citations and honest gap reporting. | Structured JSON draft |
| **5** | **Parse & Validate Draft** | `code` — JavaScript (v2, `runOnceForAllItems`) | Raw LLM response + metadata | Strips markdown fences, parses JSON inside a `try/catch` block, assembles a coach-ready summary/bullet draft, and appends `[HUMAN-IN-THE-LOOP NOTICE]`. | Formatted columns for write-back |
| **6** | **Save Draft for Coach Review** | `googleSheets` — Update (v4.5) | Parsed draft fields | Matches on `jd_id` in `Applications_Queue` and writes `status`, `tailored_cv_draft`, `evidence_citations`, `identified_gaps`, and `coach_review_status`. | Updated row ready for coach QA |

---

## 4. Error Handling & Safety Controls

* **Preventing Hallucination:** Low temperature (`0.2`), explicit negative instructions ("NEVER invent, exaggerate, or infer unstated experience"), and mandatory `[FACT_ID | SOURCE_CV_VERSION]` tagging let a career coach verify every bullet in seconds.
* **Preventing Silent Failures:**
  * *Missing Job Description:* Node 3 halts cleanly with an explicit error message before incurring LLM token spend.
  * *Unknown Candidate / Empty Archive:* Node 3 emits `error_flag: true` with a coach-action message rather than sending an empty context to the LLM.
  * *Malformed JSON Output:* Node 5 catches parse exceptions, sets `status = "Parse Error — Manual Review"`, and preserves the raw text so no work is lost.
* **Data & Privacy Discipline:** Round 1 uses 100% synthetic candidate profiles (`CAND-01` Lukas Meyer, `CAND-02` Zofia Kowalska, `CAND-03` Tobias Brandt) and synthetic mobile-gaming JDs. No real personal data enters Google Sheets or OpenAI.

---

## 5. Setup & Reproduction Guide

1. **Prepare Google Sheets:** Create one spreadsheet (e.g., `BridgeStep_CV_Tailoring_POC`) with two tabs:
   * `CV_Archive` ← import `data/synthetic_cv_archive.csv`
   * `Applications_Queue` ← import `data/synthetic_jds.csv`
2. **Import Workflow:** In n8n, open **Menu → Import from File** and select `n8n/workflow.json`.
3. **Configure Credentials:**
   * Connect **Google Sheets Trigger OAuth2 API** in `When New JD Added`.
   * Connect **Google Sheets OAuth2 API** in `Get Verified CV Facts` and `Save Draft for Coach Review`.
   * Connect **OpenAI API** in `Draft Grounded CV (OpenAI)`.
   * Select your spreadsheet in all three Google Sheets nodes.
4. **Run a Test:** Add a synthetic JD row (e.g., `JD-01`) to `Applications_Queue`, execute the workflow, and confirm that `tailored_cv_draft`, `evidence_citations`, `identified_gaps`, and `coach_review_status = "Needs Coach Review"` populate in the sheet.

---

## 6. Demo Evidence (Screenshots)

*(Add your two screenshots inside `n8n/screenshots/` and link them below before submission)*

* **Successful n8n Execution Canvas:** `![n8n Workflow Execution](screenshots/n8n_execution.png)`
* **Google Sheets Coach Review Output:** `![Applications Queue Output](screenshots/sheets_output.png)`

---

## 7. Path From Round 1 POC to Round 2 MVP

In Round 1, Google Sheets acts as a transparent, zero-infrastructure retrieval store so Chleo can inspect every verified fact directly in a spreadsheet. In **Round 2**, this exact grounding logic scales cleanly into a Python + Streamlit/FastAPI MVP with vector retrieval over uploaded `.docx` CVs, formatted `.docx` export, automated regression checks on a held-out 20-JD test set, and EU AI Act / GDPR controls.