> **AI-written (Claude). Not for ISEF submission: Dev writes all submitted text.**

# Plan to the deadline (Dec 25, 2026). Written 2026-12-05 14:50.

## Compute still to run (one at a time, laptop must be on the charger)
| Step | What it answers | Estimated time on AC | Status |
|---|---|---|---|
| relax_vo26 | relaxed O-vacancy energy → pristine under reducing gas, final calibration | ~15–25 h (like the 90-atom Ta relax: ~20 h) | paused at 10 % battery |
| screen_V_Ti | is V a shallow donor like Ta? (test of the "why Ta" rule) | ~1 h | ready |
| screen_V_Ti_rho640 | same at the cutoff the V file asks for | ~2 h | ready |
| (optional) screen_V_Ti_U52 | U sensitivity like the Ta check | ~1 h | only if V is near the threshold |

Total ≈ 1–1.5 days of plugged-in time. Each unplugged night adds about a night.

## Writing (no compute needed, mostly done)
- REPORT_DRAFT.md: complete except the final O-vacancy numbers and the H2 paragraph → update by script (final_analysis.sh) + one edit.
- ABSTRACT.md, SUMMARY_FOR_DEV.md, WEAK_POINTS.md, SYNTHESIS_RECIPE.md, METHODS.md, LIT_TABLE.md: done; refresh numbers after relax_vo26.
- Project page (artifact): republish after relax_vo26.

## Milestones
- **By ~Dec 7** (if plugged in): relax_vo26 done → final numbers everywhere, page republished.
- **By ~Dec 8**: V screen done → "why Ta" rule tested; report final.
- **Dec 8–25**: buffer. Use it for whatever Dev needs: a presentation, a poster, a printed report, practice questions (WEAK_POINTS.md).

## Risks
- Power: the main risk. Each low-battery stop costs the time unplugged plus a restart.
- relax_vo26 might relax a lot (vacancies can trigger large rearrangements) → more steps. The stop rule (1 mRy per step) bounds it.
- If V passes as a shallow donor, the explanation section changes (V becomes a second candidate); the Ta result itself is unaffected.
