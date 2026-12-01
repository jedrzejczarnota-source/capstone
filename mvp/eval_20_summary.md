# Round 2 Held-Out Evaluation Summary (20 Unseen Synthetic JDs)

**Run Timestamp:** 2026-12-01 13:44 UTC  
**Model:** `gpt-4o-mini` (`temperature=0.15`)  
**LangSmith Project:** `bridgestep-cv-tailoring-r1`

## Automated Operational Metrics (n = 20)
- **Valid JSON Outputs:** 20 / 20
- **Deterministic Citation Integrity Pass:** 20 / 20
- **Average Latency:** 9.72 s
- **Average API Cost:** 0.0617 US cents / CV

## Human Audit Status

The completed human audit found **19/20 (95.0%)** expected gaps and language alerts, including **13/14** skill gaps and **6/6** language alerts. It found **0** false gaps and **0** fabricated claims.

The single missed gap was the Apple Arcade subscription-only title requirement in `HO-10`; manual trace review found no fabricated Apple Arcade experience. The audit also confirmed correct handling of the `HO-15` numeric threshold: seven verified years of LiveOps experience satisfied the five-year requirement.
