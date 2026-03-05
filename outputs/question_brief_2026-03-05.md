# Question Brief: Retention Decline Investigation
**Generated:** 2026-03-05
**Business Context:** Mobile puzzle game (F2P/IAP) experiencing declining player retention across recent install cohorts. Need to identify root cause and most affected segments.

## Business Context Summary
- **Goal:** Arrest the retention decline and stabilize D1/D7 retention to protect LTV and UA profitability
- **Decision:** Whether to adjust game difficulty (level balancing), UA targeting, or both
- **Constraints:** Data covers Jul 31 - Oct 15, 2024 installs; 618K users
- **Stakeholders:** Product team, UA team, game design team

## All Candidate Questions (Ranked)

| Rank | Question | Category | Impact | Feasibility | Score |
|------|----------|----------|--------|-------------|-------|
| 1 | What's causing the D1 retention decline from 60% to 54% across recent cohorts? | Diagnostic | 5 | 5 | 25 |
| 2 | Which player segments (country, source, version) show the steepest retention drops? | Diagnostic | 5 | 5 | 25 |
| 3 | Are level difficulty changes in newer versions creating churn walls? | Diagnostic | 5 | 5 | 25 |
| 4 | Is the decline driven by UA quality shifts (channel mix, geo mix)? | Diagnostic | 4 | 5 | 20 |
| 5 | How much LTV is at risk from the retention decline? | Prescriptive | 4 | 4 | 16 |
| 6 | What's the monetization impact of the retention drop (ARPDAU trend)? | Descriptive | 4 | 4 | 16 |
| 7 | Are players churning at specific levels more than before? | Diagnostic | 4 | 5 | 20 |

## Deep Dive: Top 3 Questions

### Question 1: What's causing the D1 retention decline from 60% to 54%?
**Category:** Diagnostic
**Decision:** Whether to prioritize game design fixes vs UA channel optimization
**Impact:** 5 | **Feasibility:** 5

#### Hypotheses
1. **H1:** Newer app versions have introduced difficulty spikes that frustrate new players
   - If true: fail rates at specific levels will be higher in v1.85+ vs v1.68-1.76
   - Key metric: Level fail rate by version group
   - Data: tbl_level_status (action_type, result, params_level, version)

2. **H2:** UA channel mix shifted toward lower-quality traffic sources
   - If true: retention decline is concentrated in specific source_networks
   - Key metric: D1 retention by source_network, early vs late period
   - Data: tbl_installs (source_network) + tbl_sessions

3. **H3:** Geographic mix shifted toward lower-retention markets
   - If true: share of installs from low-retention countries increased
   - Key metric: Country distribution shift + per-country retention
   - Data: tbl_installs (country) + tbl_sessions

### Question 2: Which segments are most affected?
**Category:** Diagnostic
**Decision:** Where to focus remediation efforts
**Impact:** 5 | **Feasibility:** 5

### Question 3: Are level difficulty changes creating churn walls?
**Category:** Diagnostic
**Decision:** Whether to rebalance specific levels
**Impact:** 5 | **Feasibility:** 5

## Recommended Next Steps
1. Run Descriptive Analytics + Cohort Analysis on retention by segment
2. Run Root Cause Investigator on level progression data
3. Size the LTV impact of the retention decline
