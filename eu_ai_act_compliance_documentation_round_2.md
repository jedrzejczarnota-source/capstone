# EU AI Act Compliance Documentation — BridgeStep CV Tailoring Assistant

**Legal Framework:** Regulation (EU) 2024/1689 (*EU Artificial Intelligence Act*), as amended by **Regulation (EU) 2026/1744** (*Digital Omnibus on AI*, entered into force 27 July 2026) — [Official EUR-Lex Consolidated Text](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) | [EC AI Act Implementation Timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act)  
**Assessment Date:** December 2026  
**System Assessed:** *BridgeStep Evidence-Grounded CV Tailoring Assistant* (Use Case 1 — Candidate-Side RAG Drafting Tool)  
**Compliance Posture Statement:** **Compliance-Prepared (Pre-Deployment Readiness Assessment).** This document establishes BridgeStep's classification reasoning, controls, and technical documentation skeleton prior to live deployment. Formal legal sign-off by BridgeStep's Data Protection Officer (DPO) and external EU counsel is required before processing real personal data in Pilot Week 3.

---

## 1. Risk Classification & Step-by-Step Legal Reasoning

### Step 1: Does the Tool Qualify as an "AI System"? (Article 3(1))
* **Analysis:** The application uses a Large Language Model (`gpt-4o-mini`) via LangChain to infer structured CV summaries, tailored bullets, matched skills, and gap/language flags from unstructured Job Descriptions and verified candidate fact archives. It operates with varying levels of autonomy to generate text outputs that influence how a candidate's application is drafted.
* **Conclusion:** **Yes.** It falls within the EU AI Act definition of an AI system (Art. 3(1)).

### Step 2: What Is BridgeStep's Value-Chain Role? (Articles 3(3)–(4) & 25)
* **Upstream GPAI Model Provider:** OpenAI (provider of `gpt-4o-mini`, subject to Chapter V GPAI obligations applicable since 2 August 2025).
* **BridgeStep's Role — Phase 1–3 (Internal Coach Tool):** BridgeStep acts as a **Deployer** (Art. 3(4)) using an AI system under its authority in the course of a professional outplacement activity. Because BridgeStep wraps a general-purpose API into a purpose-built internal application under its own name for internal use, BridgeStep should also maintain proportional **Provider** technical documentation hygiene (Art. 25(1)(a))—which becomes mandatory if BridgeStep later commercializes a candidate-facing portal in Phase 4.

### Step 3: Prohibited AI Practices Check (Article 5)
* **Active Status:** Applicable since **2 February 2025** (with additional Digital Omnibus prohibitions on non-consensual sexual deepfakes/CSAM effective **2 December 2026**).
* **Screening Result:** **NOT PROHIBITED.**
  * No subliminal, manipulative, or deceptive techniques (Art. 5(1)(a)) — every bullet is explicitly grounded in verified candidate facts with citations.
  * No exploitation of vulnerabilities (Art. 5(1)(b)), social scoring (Art. 5(1)(c)), predictive policing (Art. 5(1)(d)), untargeted facial scraping (Art. 5(1)(e)), workplace/education emotion inference (Art. 5(1)(f)), biometric categorization (Art. 5(1)(g)), or real-time remote biometric identification (Art. 5(1)(h)).

### Step 4: High-Risk AI Systems Check (Article 6, Annex I & Annex III)
* **Annex I (Safety Component in Regulated Products):** **Not Applicable.** Software is not embedded in machinery, medical devices, toys, or aviation systems.
* **Annex III, Point 4(a) — Employment, Workers Management & Access to Self-Employment:**
  * *Statutory Scope:* Classifies as High-Risk *"AI systems intended to be used for the recruitment or selection of natural persons, in particular to place targeted job advertisements, to analyse and filter job applications, and to evaluate candidates."*
  * *BridgeStep Boundary Analysis:* **NOT HIGH-RISK.** BridgeStep's tool operates exclusively on the **candidate side** as an assistive drafting and editing tool operated by career coaches to help displaced employees present their own verified career history clearly. Specifically:
    1. It does **not** act on behalf of an employer, recruiter, or hiring manager.
    2. It does **not** filter, screen, rank, score, or compare multiple job applicants.
    3. It does **not** make or materially influence a hiring, promotion, or termination decision.
    4. Even if scrutinized under **Article 6(3)** (derogation for systems that do not pose a significant risk of harm to health, safety, or fundamental rights), the tool performs a **narrow assistive writing task** (`improve the result of a previously completed human activity` — editing a candidate's existing verified CV archive) under mandatory human-in-the-loop review, and does **not** perform profiling of natural persons.
  * *Hard Architectural Red Line:* If BridgeStep ever expanded this system to score, rank, or screen candidates for hiring studios, it would immediately cross into **Annex III Point 4(a) High-Risk** territory (enforceable **2 December 2027** under the Digital Omnibus on AI). That expansion is explicitly prohibited in `use_case_definition.md`.

### Step 5: Transparency / Limited-Risk & Horizontal Obligations (Articles 50 & 4)
* **Active Status (as of December 2026):** **Article 50 transparency obligations entered into application on 2 August 2026** and are active law today (with the transitional marking deadline for pre-existing generative systems applying **2 December 2026**).
* **Article 50 Applicability to BridgeStep:**
  * **Art. 50(1) (Direct Interaction with Natural Persons):** Applies whenever an AI system interacts directly with natural persons (unless obvious from context). In Phases 1–3, career coaches operate the tool internally—and BridgeStep displays explicit UI notices (`AI-Assisted Draft — Mandatory Human Verification`). In Phase 4 (optional candidate-facing portal), Art. 50(1) directly requires prominent upfront disclosure to candidates.
  * **Art. 50(2) (Synthetic Content Marking):** Primarily binds providers of generative AI systems outputting synthetic audio, image, video, or text, with an explicit **exemption for AI systems that perform an assistive function for standard editing or do not substantially alter the input data provided by the deployer or the semantics thereof**. Because BridgeStep's tool strictly re-organizes and edits verified candidate facts without inventing semantics, it qualifies for the assistive-editing nuance—while still maintaining full audit provenance via coach sign-off and LangSmith logging.
  * **Art. 50(4) (Text on Matters of Public Interest):** Not applicable to private job applications; even where analogous, mandatory human editorial review and responsibility apply.
* **Article 4 (AI Literacy):** Applicable since 2 February 2025 and refined by **Regulation (EU) 2026/1744** (Digital Omnibus, July 2026), which simplified mandatory corporate administrative burdens while placing greater promotional responsibility on the Commission and Member States. **BridgeStep Policy:** Regardless of the Omnibus simplification, BridgeStep voluntarily maintains a mandatory **2-hour AI Literacy & Anti-Hallucination Workshop** for all coaches before Pilot Week 3 as an essential operational risk control and proof of due diligence for B2B clients.

### Final Classification Verdict
> **Classification:** **Minimal-Risk Assistive AI System with Targeted Transparency & Governance Controls (Article 50 & Voluntary Article 4 Literacy Alignment).**  
> **Excluded From:** Article 5 Prohibited Practices and Annex III Point 4(a) High-Risk Employment AI—conditional upon strict adherence to the candidate-side-only boundary.

---

## 2. Summary of Applicable Regulatory & Best-Practice Requirements

| Obligation / Control | Legal Basis | Effective Date | Mandatory or Best Practice for BridgeStep? | BridgeStep Implementation Status |
| :--- | :--- | :---: | :---: | :--- |
| **Prohibited Practices Verification** | EU AI Act Art. 5 | 2 Feb 2025 / 2 Dec 2026 | **Mandatory** | **Prepared:** Documented negative screening; zero prohibited features. |
| **User & Candidate AI Transparency Notice** | EU AI Act Art. 50(1) | 2 Aug 2026 *(Active)* | **Mandatory** (for direct interaction) / **Adopted** internally | **Prepared:** Prominent UI disclosure banner, HITL footer, and candidate privacy/AI notice prior to Pilot Week 3. |
| **Human Editorial Responsibility & Provenance** | EU AI Act Art. 50(2) & (4) alignment | 2 Aug 2026 *(Active)* | **Best Practice / Exemption Proof** | **Implemented in MVP:** Mandatory coach verification checkbox before `.docx` export + inline `[FACT_ID]` traceability. |
| **Staff AI Literacy Training** | EU AI Act Art. 4 *(amended July 2026)* | 2 Feb 2025 / 27 Jul 2026 | **Voluntary Best Practice** (post-Omnibus) | **Planned (Pilot Week 3):** 2-hour coach workshop on RAG, citation verification, false gaps, and automation bias. |
| **Annex III High-Risk Controls (Arts. 9–15, 26–27)** | EU AI Act Arts. 6, 9–15, 26–27 | 2 Dec 2027 *(Omnibus)* | **Not Triggered** *(Conditional trigger if scope changes)* | **Boundary Enforced:** Contractual & technical prohibition against employer-side screening/ranking. |
| **Parallel GDPR Compliance** | EU AI Act Art. 2(7) + GDPR | Active | **Mandatory** | **Prepared:** Documented in `compliance/gdpr_documentation.md`. |

---

## 3. Conformity Assessment Summary (Pre-Deployment Readiness)

*(Proportional 1.5-page self-assessment aligned with EU AI Act governance principles and Annex VI internal control structure, prepared for CEO Chleo and BridgeStep's DPO.)*

### 3.1 System Identification & Intended Purpose
* **System Name:** BridgeStep Evidence-Grounded CV Tailoring Assistant (`v1.0-MVP`).
* **Intended Purpose:** Assist BridgeStep career coaches in drafting tailored, editable `.docx` CV drafts for displaced mobile games professionals across Germany and Poland, strictly grounded in each candidate's verified prior CV archive.
* **Reasonably Foreseeable Misuse Evaluated:**
  1. *Misuse A — Employer-Side Filtering:* A coach or corporate sponsor attempts to run 20 candidate CVs against one JD to pick "the best applicant." **Control:** UI accepts strictly **one** candidate per session; produces no numeric candidate score or cross-candidate ranking; SOP explicitly forbids hiring-side use.
  2. *Misuse B — Unverified Rubber-Stamping:* A busy coach exports and emails a draft without reading it. **Control:** Export button is disabled until the coach ticks the explicit HITL sign-off; side-by-side source verification table reduces review friction; 20% weekly lead-coach audit catches rubber-stamping.
  3. *Misuse C — Uploading Sensitive PII to Unapproved Endpoints:* **Control:** Round 1–2 uses 100% synthetic data; Pilot Week 3 blocks live uploads until OpenAI EU Data Residency + Zero Data Retention + automated PII redaction are active.

### 3.2 Governance, Risk Management & Quality Controls (Art. 9 & Art. 17 Alignment)
Although formal Art. 9/17 Quality Management Systems are legally mandatory only for High-Risk providers, BridgeStep adopts a lightweight, SME-proportional version to satisfy Chleo's zero-black-box standard:
* **Pre-Deployment Held-Out Testing:** The MVP is evaluated on a separate **20-JD held-out synthetic test suite** (`data/heldout_test_jds_20.csv`) isolated from Round 1 prompt tuning, scored manually by a human (never AI self-grading) across *Expected Gaps Found*, *False Gaps Raised*, and *Unflagged Fabricated Claims*.
* **Deterministic Technical Guardrail:** Every output undergoes a programmatic Python regex verification checking that 100% of cited `[FACT_ID]` tags exist in that exact candidate's verified archive—independently of the LLM.
* **Continuous Post-Deployment Monitoring (Art. 72 Alignment):** Every generation call is traced in **LangSmith EU** (`latency`, `tokens`, `cost`, `citation_check`, `model_version`), reviewed weekly during the 8-week pilot and monthly post-rollout.

### 3.3 Human Oversight Assessment (Art. 14 Alignment)
* **Level of Autonomy:** Zero autonomous external actions. The tool cannot email employers, submit job applications, or overwrite master candidate records.
* **Interpretability & Contestability:** Every drafted bullet links visually side by side to its verbatim verified source fact (`[FACT_ID | SOURCE_CV_VERSION]`). Coaches can edit any sentence directly in the UI or in Microsoft Word, or reject the draft entirely.
* **Cross-Border Fairness Control:** Unmet non-negotiable language requirements (`language_alerts`) are separated into a dedicated red warning banner so neither coaches nor candidates waste time or overlook cross-border blockers.

### 3.4 Conformity & Pre-Pilot Sign-Off Verdict
* **Formal Conformity Assessment Procedure Required Under Law:** **None** (Annex VI / Annex VII conformity assessments and CE marking apply strictly to High-Risk AI systems).
* **BridgeStep Internal Readiness Status:** **Ready for Synthetic Demo & Controlled Pilot Preparation.** Before transitioning from synthetic data to live candidate CVs in Pilot Week 3, three gates must be signed off:
  1. DPO approval of GDPR DPIA and signed OpenAI EU Data Residency / Zero-Data-Retention DPA.
  2. Completion of human-verified 20-JD held-out test meeting quality thresholds (0 unflagged fabrications, <= 5% false gaps).
  3. Delivery of the 2-hour Coach AI Literacy Workshop to all 8 Berlin pilot coaches.
* **Re-Assessment Trigger:** Any future product change introducing candidate scoring, employer-side filtering, automated job submission, or Phase 4 external commercialization triggers a mandatory fresh EU AI Act legal review prior to build.

---

## 4. Technical Documentation Outline (Annex IV–Aligned Skeleton)

*(Proportional technical documentation Table of Contents modeled on EU AI Act Annex IV and SME simplified documentation principles, maintained in this repository and updated prior to Pilot Week 3.)*

```text
TECHNICAL DOCUMENTATION — BRIDGESTEP CV TAILORING ASSISTANT (v1.0)
├── 1. General System Description
│   ├── 1.1 System Identity, Version & Owner (BridgeStep Career Partners — DE/PL Games Practice)
│   ├── 1.2 Intended Purpose & Strict Candidate-Side Scope Boundary (use_case_definition.md)
│   ├── 1.3 Explicit Out-of-Scope Red Lines (Exclusion of Annex III Point 4(a) Recruitment AI)
│   └── 1.4 Target Users (Career Coaches) & Affected Natural Persons (Displaced Candidates)
├── 2. System Architecture & Development Process
│   ├── 2.1 High-Level Data & Control Flow (MVP: Streamlit + pandas -> Production: EU Postgres/pgvector)
│   ├── 2.2 Third-Party GPAI Model Dependency (OpenAI gpt-4o-mini, pinned version, temp 0.15, JSON mode)
│   ├── 2.3 Prompt Engineering & Anti-Hallucination / Anti-False-Gap System Rules (mvp/app.py)
│   ├── 2.4 Programmatic Guardrails (Candidate Isolation, Regex Citation Check, Graceful Error Handling)
│   └── 2.5 Infrastructure & EU Data Residency Configuration (Render Frankfurt, OpenAI EU, LangSmith EU)
├── 3. Data Governance & Input Specifications
│   ├── 3.1 Synthetic Development & Testing Datasets (data/data_documentation.md)
│   ├── 3.2 Production Candidate CV Archive Schema & PII-Masking Specification
│   └── 3.3 Data Retention, 30-Day Auto-Purge & GDPR Art. 17 Deletion Architecture
├── 4. Validation, Testing & Performance Metrics
│   ├── 4.1 Round 1 Baseline Telemetry (10-Run LangSmith Benchmark: 8.79s, 0.0631¢/CV)
│   ├── 4.2 Round 2 Held-Out Evaluation Methodology (20 Unseen Synthetic JDs — mvp/eval_20.py)
│   ├── 4.3 Human-Audited Quality Metrics (Expected Gaps Found, False Gaps Raised, Fabricated Claims)
│   └── 4.4 Known Limitations (Context Limits, Ambiguous JDs, Idiomatic Tone Polishing)
├── 5. Human Oversight & Transparency Measures
│   ├── 5.1 Side-by-Side Citation Verification UX & Mandatory HITL Sign-Off Gate
│   ├── 5.2 Cross-Border Language Blocker Alert Specification
│   ├── 5.3 Art. 50 Transparency Notices (Coach UI Banner & Candidate Disclosure Form)
│   └── 5.4 Coach AI Literacy Training Curriculum (Art. 4 Alignment)
├── 6. Risk Management & Post-Deployment Monitoring
│   ├── 6.1 4-Domain Risk Register & Mitigations (roi_risk_assessment.md)
│   ├── 6.2 LangSmith EU Trace Logging & Weekly Pilot Audit SOP
│   ├── 6.3 Incident Response & Model Rollback Runbook
│   └── 6.4 Change-Management & Re-Classification Trigger Policy (Preventing High-Risk Drift)
└── 7. Change Log & Sign-Off Approvals
    ├── 7.1 Version History (Round 1 POC -> Round 2 Hardened POC & MVP -> Pilot v1.0)
    └── 7.2 DPO, Head of Coaching & CEO Pre-Pilot Sign-Off Signatures
```

---

### Regulatory Sources
1. **EU AI Act (Consolidated Text):** [Regulation (EU) 2024/1689 on EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) (including Digital Omnibus amendments effective 27 July 2026).
2. **Digital Omnibus on AI (Regulation (EU) 2026/1744):** [European Commission — AI Omnibus Enters Into Force (27 July 2026)](https://digital-strategy.ec.europa.eu/en/news/ai-omnibus-enters-force).
3. **Official Implementation Timeline:** [European Commission AI Act Service Desk — Timeline for Implementation](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act).