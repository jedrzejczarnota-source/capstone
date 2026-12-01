# GDPR Documentation — BridgeStep Evidence-Grounded CV Tailoring Assistant

**Legal Framework:** Regulation (EU) 2016/679 (*General Data Protection Regulation — GDPR*) — [Official EUR-Lex Text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), supplemented by German **BDSG** (Federal Data Protection Act, incl. § 26 for employee/coach data) and Polish **UODO** guidance.  
**Data Controller:** *BridgeStep Career Partners* (Berlin, Germany & Warsaw, Poland)  
**Compliance Posture Statement:** **Compliance-Prepared (Pre-Deployment Privacy Pack).** Round 1 and Round 2 artifacts process **100% synthetic data only** (zero personal data). The controls below define the mandatory privacy architecture required before onboarding real outplacement candidates in Pilot Week 3, subject to formal review by BridgeStep's Data Protection Officer (DPO).

---

## 1. End-to-End Data Flow Map

### 1.1 Current State (Round 1–2 Demo & MVP Sandbox)
* **Data Scope:** 100% synthetic profiles (`CAND-01` Lukas Meyer, `CAND-02` Zofia Kowalska, `CAND-03` Tobias Brandt) and synthetic JDs stored in local CSVs / demo Google Sheet. **No real natural persons are identifiable -> GDPR does not apply to the sandbox**, though controls are designed to mirror production.

### 1.2 Target Production Data Flow (Pilot Week 3 -> Full DE/PL Rollout)

```text
[1. Candidate] ──(Opt-in Consent + Prior CVs)──► [2. BridgeStep Career Coach (Berlin/Warsaw)]
                                                          │
                                                          ▼
                                            [3. BridgeStep Web App (Render EU — Frankfurt)]
                                              ├── Direct PII Vault (Name, Email, Phone, Address)
                                              │     └── Stored ONLY in EU PostgreSQL (Frankfurt)
                                              │         (NEVER sent to external LLM or LangSmith)
                                              └── Pseudonymized Fact Archive (CAND-UUID + Career Facts)
                                                          │
                                       (TLS 1.3 · Zero Data Retention · EU Endpoint)
                                                          ▼
                                            [4. OpenAI API — EU Data Residency (eu.api.openai.com)]
                                              └── Drafts cited JSON bullets + gap/language flags
                                                  (Zero model training; zero prompt retention)
                                                          │
                                                          ▼
                                            [5. BridgeStep App: Re-Attach Header + Side-by-Side QA]
                                              ├── Redacted Trace Metadata (tokens, latency, fact IDs)
                                              │     └──► [6. LangSmith EU (eu.api.smith.langchain.com)]
                                              └── Coach Review + Mandatory HITL Approval
                                                          │
                                                          ▼
                                            [7. Editable .docx Export] ──► [Candidate Final Approval]
                                                                                   │
                                            [Auto-Purge Cron: 30 days post-engagement or Art. 17 request]
```

**Why Google Sheets & Pinecone Free Tier Are Excluded From Production:**
* **Google Sheets (POC only):** Lacks row-level RBAC, creates shadow copies, and makes auditable Art. 17 erasure error-prone.
* **Pinecone Free Starter Tier:** Hosted exclusively in the US (`us-east-1`), introducing unnecessary Chapter V third-country storage for candidate career archives. Production instead consolidates relational PII and vector embeddings inside a single **EU-hosted PostgreSQL + `pgvector` (Frankfurt)** database.

---

## 2. Record of Processing Activities (RoPA — GDPR Article 30)

| # | Processing Activity | Purpose of Processing | Data Subjects | Categories of Personal Data | Lawful Basis (GDPR Art. 6) | Retention Period | Recipients / Sub-Processors |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Candidate CV Archive Ingestion & Verification** | Store candidate's verified prior CVs and extracted career facts to prevent fabrication during tailoring | Outplacement candidates (displaced employees) | Identity (name, city), contact details, employment history, education, skills, languages *(strict instruction: strip photos, DOB, health/union details)* | **Art. 6(1)(b)** *(Performance of outplacement coaching contract)* + explicit **Art. 6(1)(a)** opt-in consent for AI-assisted drafting | Active coaching engagement + **30 days** post-completion (or immediate deletion upon Art. 17 request) | Internal BridgeStep coaches (assigned only); Render EU & EU PostgreSQL hosting (Frankfurt) |
| **2** | **Pseudonymized AI CV Drafting** | Generate role-specific CV bullet drafts, citations, and skill/language gap flags from verified career facts | Outplacement candidates *(pseudonymized via UUID)* | Pseudonymized work history, metrics, skills, education, languages *(direct PII stripped prior to API call)* | **Art. 6(1)(a)** *(Explicit candidate opt-in for AI-assisted drafting; non-AI manual coaching remains available without penalty)* | **0 days (Zero Data Retention)** at LLM API provider | OpenAI Ireland Ltd. / OpenAI API (**EU Data Residency** + signed DPA + ZDR) |
| **3** | **Coach Review & `.docx` Delivery** | Enable mandatory human-in-the-loop QA and deliver editable Word CV to candidate | Outplacement candidates | Tailored CV text + re-attached candidate header | **Art. 6(1)(b)** *(Contract performance)* | Stored in BridgeStep EU workspace for 30 days post-engagement; candidate keeps own `.docx` | Assigned BridgeStep coach; candidate directly |
| **4** | **Technical Observability & Quality Auditing** | Monitor latency, API cost, citation integrity, and prompt errors | Indirectly candidates *(redacted)*; internal coaches *(user ID)* | Prompt/output telemetry with direct PII stripped; token counts, latency, `citation_check` flags | **Art. 6(1)(f)** *(Legitimate interest: service reliability, cost control & anti-hallucination QA)* | **90 days** rolling purge in LangSmith EU | LangChain / LangSmith (**EU endpoint**: `eu.api.smith.langchain.com` + DPA) |
| **5** | **Pilot Timing & Adoption Metrics** | Measure coach review time and tool adoption during the 8-week Berlin pilot | BridgeStep career coaches (employees) | Coach ID, draft count, self-logged review minutes, usability ratings | **Art. 6(1)(b) / German BDSG § 26** *(Employment context; voluntary pilot participation; aggregated for reporting—never used for punitive employee surveillance)* | **6 months** (aggregated into anonymous pilot report; raw logs deleted) | Head of Coaching & Pilot Lead *(consult Works Council / Betriebsrat if applicable in Berlin)* |

---

## 3. Short Data Protection Impact Assessment (DPIA — GDPR Article 35)

### 3.1 Highest-Risk Processing Identified
**Activity Assessed:** *Ingestion, structured storage, and external LLM API processing of detailed candidate CV histories (Activities #1 & #2).*  
**Why a Short DPIA Is Conducted:** Although the system does **not** perform automated hiring decisions or large-scale profiling, it uses a **new technology (Generative AI / LLM)** to process detailed personal career data of **potentially vulnerable data subjects** (recently laid-off employees) across two EU Member States (Germany & Poland), with incidental risk of **Article 9 special-category data** appearing in uploaded CVs (e.g., German CV photos revealing ethnicity, parental/medical gap notes, union membership, or religious affiliation).

### 3.2 Necessity & Proportionality Assessment
* **Data Minimization (Art. 5(1)(c)):** Direct identifiers (full name, email, phone, home address, date of birth, photo) are **not needed** by the LLM to tailor experience bullets and are stripped/pseudonymized before any API call.
* **Purpose Limitation (Art. 5(1)(b)):** Candidate data is used strictly to draft CVs for that exact candidate. Cross-candidate fact leakage is blocked at both database query and application code layers. OpenAI API terms with Zero Data Retention strictly prohibit training models on BridgeStep inputs.
* **Freedom of Choice:** Candidates may decline AI-assisted drafting and receive traditional manual coaching with zero detriment, ensuring consent under Art. 6(1)(a) is freely given (Art. 7(4)).

### 3.3 Privacy Risk Evaluation & Residual Risk

| Privacy Risk | Inherent Risk (Before Controls) | Technical & Organizational Mitigations | Residual Risk (After Controls) |
| :--- | :---: | :--- | :---: |
| **1. Accidental Art. 9 Special-Category Data Exposure** *(health gaps, CV photos, union roles in uploaded CVs)* | High | Coach intake checklist + automated text-only ingestion (strips images/photos) + regex PII/sensitive-term warning before ingestion; Art. 4 coach privacy training. | **Low** |
| **2. Unauthorized Retention or Model Training by LLM Vendor** | High | Commercial API tier only (never consumer ChatGPT); signed OpenAI DPA with **Zero Data Retention (ZDR)** + **EU Data Residency** enabled; verified no-training contract clause. | **Low** |
| **3. Cross-Candidate Data Leakage in Multi-Tenant Workspace** | Medium-High | Per-candidate `candidate_id` row-level isolation in EU PostgreSQL + deterministic application-layer filter + automated citation verifier catching any foreign `fact_id`. | **Low** |
| **4. Reputational Harm From Inaccurate Personal Data (Art. 5(1)(d) Accuracy)** | High | Evidence-grounded prompting + side-by-side source QA + mandatory human coach & candidate approval prior to any external use. | **Low** |
| **5. Excessive Data Retention / Forgotten CVs** | Medium | Automated 30-day post-engagement purge job in EU PostgreSQL; 90-day rolling purge on redacted LangSmith EU logs; no local spreadsheets. | **Low** |

**DPIA Conclusion & Consultation Status:** Residual privacy risks are reduced to **Low** once all Pilot Week 3 technical mitigations are active. **Formal DPO review and written sign-off are required prior to processing any real candidate data.** *(No prior consultation with the Berlin BfDI / Polish UODO under Art. 36 is anticipated given low residual risk.)*

---

## 4. Data Subject Rights Support (GDPR Articles 12 & 15–22)

BridgeStep handles all candidate privacy requests within **1 month** (Art. 12(3), targeting **<= 5 business days** operationally) via a dedicated `privacy@bridgestep.example` workflow:

| GDPR Right | How BridgeStep Fulfils It in Production |
| :--- | :--- |
| **Right to Be Informed (Arts. 13–14)** | Plain-language candidate Privacy & AI Notice delivered at onboarding explaining EU processing, pseudonymized LLM use, retention, and manual opt-out right. |
| **Right of Access (Art. 15)** | 1-click admin export from EU PostgreSQL returning the candidate's stored verified fact archive, consent timestamp, and any retained `.docx` drafts. |
| **Right to Rectification (Art. 16)** | Coach or candidate updates/corrects any verified fact directly in the candidate's archive immediately; updated facts flow into all subsequent drafts. |
| **Right to Erasure / "Right to Be Forgotten" (Art. 17)** | Hard-delete cascading query by `candidate_id` in EU PostgreSQL (wipes PII vault, verified facts, embeddings, and stored drafts). Because OpenAI ZDR retains zero prompts and LangSmith EU stores only PII-stripped traces, no personal data remains downstream. |
| **Right to Restrict Processing (Art. 18) & Withdraw Consent (Art. 7(3))** | Single status flag (`ai_opt_in = false`) immediately locks the candidate out of AI drafting while preserving access to standard human coaching. |
| **Right to Data Portability (Art. 20)** | Export verified fact archive as machine-readable `.csv`/`.json` plus final approved CVs in `.docx`. |
| **Right Not to Be Subject to Solely Automated Decision-Making (Art. 22)** | **Not Triggered — Safeguarded by Design.** No decision producing legal or similarly significant effects is made solely by automated processing: the system only drafts text, requires mandatory human coach verification, and requires the candidate's own approval before applying to any studio. |

---

## 5. Third-Party Sub-Processors & Cross-Border Transfers (Chapter V)

| Vendor / Sub-Processor | Role | Data Processed | Hosting / Processing Region | Transfer Mechanism & Contractual Safeguards |
| :--- | :--- | :--- | :--- | :--- |
| **OpenAI (OpenAI Ireland Ltd. / OpenAI, LLC)** | LLM inference (`gpt-4o-mini`) | Pseudonymized career facts + JD text *(direct PII stripped)* | **EEA / EU Data Residency** (`eu.api.openai.com`) | Signed **GDPR DPA** + **Zero Data Retention (ZDR)** + EU Data Residency ([OpenAI Docs](https://developers.openai.com/api/docs/guides/data-residency)); fallback **EU–US Data Privacy Framework (DPF)** & **2021 EU Standard Contractual Clauses (SCCs)** for any incidental US support metadata. |
| **Render (EU Region)** | Web application & managed EU PostgreSQL/`pgvector` hosting | Candidate PII vault, verified facts, drafts | **Frankfurt, Germany (EEA)** | Signed DPA; data encrypted in transit (TLS 1.3) and at rest (AES-256); SCCs/DPF for US corporate parent support access. |
| **LangChain, Inc. (LangSmith EU)** | LLM trace observability & cost/latency monitoring | Redacted prompts/outputs, latency, token counts *(no direct PII)* | **EU Region** (`eu.api.smith.langchain.com`) | Signed DPA + EU-hosted instance + 90-day retention cap + SCCs/DPF for US parent. |
| **n8n GmbH** *(if retained alongside MVP)* | Workflow automation (Berlin-based EU vendor) | Queue metadata (if used in ops) | **EEA (Frankfurt / EU Cloud)** or BridgeStep self-hosted | German/EU entity; native GDPR DPA; zero third-country transfer required. |
| **Pinecone *(Rejected for Production)*** | *Evaluated & Rejected* | *N/A* | *Starter tier is US-only (`us-east-1`)* | *Rejected to minimize US sub-processors and avoid paid Builder tier overhead; replaced by EU PostgreSQL + `pgvector`.* |

### Summary Pre-Pilot Privacy Checklist (Before Week 3 Live Data)
- [ ] Execute DPAs with OpenAI (EU Data Residency + ZDR enabled), Render (Frankfurt), and LangSmith (EU endpoint).
- [ ] Enable automated PII-stripping pre-step so names, emails, phone numbers, addresses, and photos never leave EU PostgreSQL.
- [ ] Publish Candidate Privacy & AI Opt-In Notice (DE / PL / EN) and record explicit consent timestamps.
- [ ] Complete formal DPO sign-off on this DPIA and brief Berlin employee representatives (if applicable) on voluntary pilot timing logs.

---

### Legal & Vendor Sources
1. **GDPR Official Text:** [Regulation (EU) 2016/679 on EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng).
2. **OpenAI EU Data Residency & API Data Controls:** [OpenAI API Data Residency Guide](https://developers.openai.com/api/docs/guides/data-residency) & [OpenAI Europe Data Residency Announcement](https://openai.com/index/introducing-data-residency-in-europe/).
3. **EU AI Act / GDPR Interplay:** [Regulation (EU) 2024/1689, Article 2(7)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng).