# Close the Loop: Retention Decline Investigation

## Recommendations Tracking

| # | Recommendation | Confidence | Decision Owner | Success Metric | Follow-up Date | Fallback Plan |
|---|---------------|-----------|----------------|----------------|---------------|---------------|
| 1 | Rebalance Level 15 difficulty (reduce fail rate from 62% to ~45%) | HIGH | Game Design Lead | D1 retention recovers to 57%+ within 4 weeks of deployment | Week 4 post-deploy | If D1 does not recover by 2pp within 4 weeks, investigate other levels (L9 also shows +3.5pp increase) and session-level engagement drop-off |
| 2 | Investigate v1.93 retention cliff (46.1% D1 vs 54.5% for v1.91) | MEDIUM | Engineering Lead | Root cause identified and fixed in next release | 2 weeks from today | If no bug found, run A/B test on v1.91 vs v1.93 to isolate the regression |
| 3 | Review UA channel allocation as install volume declined 70% | LOW | UA / Growth Lead | Install volume stabilized at target level with retention-optimal channel mix | 4 weeks from today | If UA budget is intentionally reduced, shift focus to improving organic retention (currently 12pp below paid) |

## Key Assumptions to Monitor

1. **ARPDAU stability** -- Current $0.07 ARPDAU underpins revenue sizing. If ARPDAU changes significantly, re-size the opportunity.
2. **Install volume trajectory** -- If installs continue declining below 3K/day, the revenue impact of retention fixes diminishes.
3. **Level 15 as causal** -- The Level 15 difficulty spike is correlated with retention decline but causation requires the A/B test of a fix.

## Analysis Refresh Trigger

Re-run this analysis when:
- Level 15 fix has been deployed for 4+ weeks (to measure D1 impact)
- A new major app version is released (to check for new regression)
- UA strategy changes significantly (to reassess channel mix effects)

## Confidence Grade: B (78/100)

All findings validated directionally. Minor sensitivity to cohort boundary definitions. No blockers found.
