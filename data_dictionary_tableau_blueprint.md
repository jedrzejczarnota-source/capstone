# Dataset Documentation (`mobile_games_outplacement_synthetic.csv`)

## 1. Data Provenance & Compliance Notice
* **Status:** **100% Synthetic Data** (no real candidate records, no personal data, no proprietary client records).
* **Size:** 90 application records across 13 columns, modeling one quarter of outplacement activity at *BridgeStep Career Partners* (Germany & Poland mobile games practice).
* **Empirical Grounding:** Synthetic distributions are calibrated to the 2025–2026 benchmarks in `research/sector_research.md`:
  * Generic vs. tailored JD hard-skill match (~34% vs. ~82%, reflecting Enhancv's 33% baseline and tailored lift).
  * Cross-border EU English-language mobility (~40% of applications cross borders between Germany, Poland, Finland, Sweden, Netherlands, and the UK).
  * Realistic friction across three workflows: **Generic CV** (fast, poor results), **Manual Coach-Tailored** (strong results, severe time/turnaround bottleneck), and **Unverified Generic AI** (faster, but high factual-error rate requiring coach cleanup).

## 2. Schema (Data Dictionary)

| Column | Type | Description |
| :--- | :--- | :--- |
| `application_id` | String | Unique synthetic record ID (`APP-001` to `APP-090`). |
| `candidate_country` | String | Country where the displaced candidate is based (`Germany`, `Poland`). |
| `target_country` | String | Country of the hiring mobile games studio (`Germany`, `Poland`, `Finland`, `Sweden`, `Netherlands`, `UK`). |
| `target_city` | String | Studio hub city (`Berlin`, `Hamburg`, `Munich`, `Warsaw`, `Wroclaw`, `Krakow`, `Helsinki`, `Stockholm`, `Amsterdam`, `London`). |
| `role_family` | String | Mobile games specialization (`Product & LiveOps`, `Engineering (Unity/C#)`, `Game Design & Economy`, `User Acquisition & Marketing`, `Art & UI/UX`, `QA & Production`). |
| `seniority` | String | Candidate level (`Mid`, `Senior`, `Lead`). |
| `prior_cv_versions` | Integer | Number of existing CV versions the candidate brought into coaching (1–6). |
| `tailoring_approach` | String | Method used: `Generic CV`, `Manual Coach-Tailored`, or `Unverified Generic AI`. |
| `jd_skill_match_pct` | Integer | % of required hard skills from the job description matched in the submitted CV. |
| `coach_prep_minutes` | Integer | Total coach + candidate drafting/review time in minutes per application. |
| `turnaround_days` | Float | Elapsed days from receiving the JD to delivering the final `.docx` package. |
| `factual_errors_flagged` | Integer | Hallucinated tools, inflated metrics, or unverified claims caught during coach QA. |
| `interview_invited` | String | Whether the application resulted in a recruiter/hiring manager interview (`Yes`/`No`). |

## 3. Recommended Tableau Dashboard Views (5–6 Tiles for Chleo)

Import `mobile_games_outplacement_synthetic.csv` directly into **Tableau Desktop / Tableau Public** (`Connect → Text File`) to build a 1-screen executive dashboard:

1. **KPI Banner (Top Row):** Total Applications (`90`), Cross-Border Applications (`% where candidate_country != target_country`), Avg Prior CVs per Candidate (`~3.9`), Avg Manual Tailoring Time (`~84 min`).
2. **The Core Trade-Off — Quality vs. Time (Grouped Bar / Scatter):** `tailoring_approach` vs. `AVG(coach_prep_minutes)` and `AVG(jd_skill_match_pct)`. *Story:* Manual tailoring delivers 83% skill match vs. 34% for Generic CVs—but consumes 85+ minutes and 4.6 days per application.
3. **Why Tailoring Pays Off (Bar Chart):** Interview Conversion Rate (`% Yes` of `interview_invited`) by `tailoring_approach`. *Story:* Manual tailoring converts at ~37% vs. ~10% for generic CVs (nearly 4x higher).
4. **Validating Chleo's Fear — "Black-Box" AI Errors (Highlight Bar — Coral):** `% of Applications with factual_errors_flagged > 0` by `tailoring_approach`. *Story:* Unverified generic AI produces factual errors in **48%** of drafts—justifying why RAG grounded in verified prior CVs + human review is essential.
5. **Cross-Border Corridor (Stacked Bar or Map):** `candidate_country` broken down by `target_country` / `target_city`. *Story:* Shows active DE ↔ PL and wider EU English-language hiring hubs.
6. **Where Coach Time Goes (Horizontal Bar):** `SUM(coach_prep_minutes)` or `AVG(prior_cv_versions)` by `role_family`. *Story:* Highlights `Product & LiveOps`, `Game Design & Economy`, and `Engineering (Unity/C#)` as the highest-effort niches to target first in a pilot.