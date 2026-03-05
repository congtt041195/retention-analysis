# Opportunity Sizing: Retention Decline Fix

## Opportunity
Fix Level 15 difficulty spike and recover ~5pp of D1 retention lost over the past 10 weeks.

## Impact Model

```
Impact = Users Affected × Improvement Rate × Value per User Day
```

### Baseline Metrics (from BigQuery)

| Metric | Value | Source |
|--------|-------|--------|
| Avg weekly installs (recent) | 38,462 | tbl_installs Sep-Oct 2024 |
| Current D1 retention | ~55% | Weekly cohort analysis |
| Target D1 retention (pre-decline) | ~60% | Jul-Aug 2024 baseline |
| ARPDAU | $0.070 | tbl_monetization / tbl_sessions |
| Avg DAU | 106,128 | tbl_sessions Aug-Oct 2024 |
| Avg daily revenue | $7,427 | tbl_monetization |
| D14 retention | 31.1% | Cohort analysis |
| D30 retention | 23.6% | Cohort analysis |

### Scenario Analysis

#### Scenario 1: Level 15 Fix Recovers 3pp of D1 (Conservative)

- **Additional D1 retained users per week:** 38,462 × 0.03 = **1,154 users/week**
- **Downstream D7 impact (assume 0.6× D1 lift):** +1.8pp D7 = ~692 additional D7 users/week
- **Additional DAU contribution (steady state):** ~1,154 users × 7 active days avg = **~8,078 additional DAU**
- **Revenue impact:** 8,078 × $0.07 = **$565/day = $16,960/month**
- **Annual impact:** **~$203K**

#### Scenario 2: Level 15 Fix + UA Optimization Recovers 5pp (Base Case)

- **Additional D1 retained users per week:** 38,462 × 0.05 = **1,923 users/week**
- **Additional DAU contribution:** ~1,923 × 7 = **~13,461 additional DAU**
- **Revenue impact:** 13,461 × $0.07 = **$942/day = $28,270/month**
- **Annual impact:** **~$339K**

#### Scenario 3: Full Recovery to 60% D1 + UA Volume Recovery (Optimistic)

- **Assumes** install volume recovers to 60K/week and D1 returns to 60%
- **Additional D1 retained users per week:** (60,000 × 0.60) - (38,462 × 0.55) = 36,000 - 21,154 = **14,846 users/week**
- **Additional DAU contribution:** ~14,846 × 7 = **~103,922 additional DAU**
- **Revenue impact:** 103,922 × $0.07 = **$7,275/day = $218K/month**
- **Annual impact:** **~$2.6M**

### Sensitivity Analysis

| Assumption | Low | Base | High | Impact on Annual Revenue |
|-----------|-----|------|------|-------------------------|
| D1 recovery (pp) | 2pp | 5pp | 7pp | $135K → $339K → $475K |
| ARPDAU | $0.05 | $0.07 | $0.10 | $242K → $339K → $484K |
| Install volume (weekly) | 25K | 38K | 60K | $223K → $339K → $534K |
| Days active per retained user | 5 | 7 | 10 | $242K → $339K → $484K |

**Most sensitive assumption:** Install volume — if UA spend recovers alongside the game fix, impact scales 1.6×. ARPDAU is the second most sensitive lever.

### Break-Even Analysis

At $0.07 ARPDAU and 38K weekly installs:
- **1pp D1 improvement** = ~$68K annual revenue
- **Engineering effort to rebalance Level 15:** Estimated 1-2 sprint effort
- **Break-even:** Achieved within 1 month even in conservative scenario

## Confidence & Caveats

- **HIGH confidence:** The D1 retention decline is real and quantified (validated at B grade)
- **MEDIUM confidence:** Level 15 is a significant contributor but not the sole cause — the decline is systemic
- **LOW confidence:** Exact revenue recovery depends on ARPDAU stability and UA volume, both of which are independently trending
- **Key risk:** Even after fixing Level 15, organic share increase and UA budget reduction may keep blended retention below historical levels

## Recommendation

**High confidence fix:** Rebalance Level 15 difficulty (reduce fail rate from ~62% to ~45%). Expected 2-3pp D1 lift for $135K-$200K annual revenue recovery. Low engineering cost, fast to implement and measure.

**Medium confidence:** Combine with UA channel review and v1.93 bug investigation for full 5pp+ recovery potential.
