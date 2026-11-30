# Capstone Round 1: no presentation, submit on GitHub + update the sheet

Hi everyone,

A quick update on Round 1:

**You do NOT need to prepare a presentation for Round 1.** Instead:

1. **Push all your Round 1 work to your GitHub repo** before **today, Monday 30 Nov, 6 pm**.
2. **Update the checklist spreadsheet:** add your **GitHub link**, sector, company size and use case, and tick each box that is done.
   👉 https://docs.google.com/spreadsheets/d/1IHZlxXGQpGjF2oLWv2XeltMRh-Mfr8B5KBEF9g9EXYA/edit?gid=869947181

**If your GitHub link is not in the sheet, I can't review your work.** Please also make sure your repo is **public**.

## What to have in your repo

| # | What | Where |
|---|---|---|
| 1 | **Sector research:** sector, company size, the problem with numbers and **sources** | `research/sector_research.md` |
| 1 | **Your data:** public or synthetic, labelled (real / synthetic / estimate) | `data/` |
| 2 | **Opportunities & risks** (a table is enough) | `research/opportunities_risks.md` |
| 3 | **2–3 use cases** + why they fit your company size | `research/use_cases.md` |
| 4 | **Dashboard:** Tableau (.twbx) or Power BI (.pbix), 5–7 metrics for Chleo. Add a Tableau Public link or screenshots if you can | `dashboard/` |
| 4 | **Dashboard documentation** (half a page is fine): data used, the metrics with one line each, key insight | `dashboard/dashboard_documentation.md` |
| 5 | **n8n workflow** for ONE use case, exported from n8n | `n8n/workflow.json` |
| 5 | **Workflow documentation:** what each node does | `n8n/workflow_documentation.md` |
| 6 | **LangSmith:** a small test dataset + screenshots of traces (input, output, time, cost) | `langsmith/` |
| 7 | **Cost estimate** with assumptions and sources | `cost_estimation/cost_analysis.md` |
| 7 | **Timeline:** prototype, pilot, rollout | `cost_estimation/timeline_estimate.md` |
| + | **README** (what the project is + where to find each part), **requirements.txt**, **.env.example** (key names only, **never real keys**) | repo root |

## Repo structure

```
capstone-round1/
├── data/
├── research/
│   ├── sector_research.md
│   ├── opportunities_risks.md
│   └── use_cases.md
├── dashboard/
│   ├── dashboard.twbx   (or .pbix)
│   └── dashboard_documentation.md
├── n8n/
│   ├── workflow.json
│   └── workflow_documentation.md
├── langsmith/
├── cost_estimation/
│   ├── cost_analysis.md
│   └── timeline_estimate.md
├── feedback/
│   └── round1_decision.md   (after my feedback)
├── requirements.txt
├── README.md
└── .env.example
```

## What happens next

- I review your repo and send you **written feedback** with your Round 1 scores.
- After my feedback, you write **`feedback/round1_decision.md`**: do you **KEEP** or **CHANGE** your industry or use case, and why? Changing is allowed and **does not cost points**.

Use this template for the decision file:

```
# Round 1 Decision

## Feedback summary
- (2–3 main points from my feedback)

## Decision
KEEP | CHANGE (industry / use case)

## Why
...

## If CHANGE: what changes
- New industry / sector / size / use case:
- Why the feedback led to this:

## Round 2 focus
- POC improvements:
- MVP scope (the one capability that must run):
- Compliance / ROI / strategy priorities:
```

Questions? Just message me. Good luck with the last push!
