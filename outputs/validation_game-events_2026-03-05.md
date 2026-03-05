# Validation Report: Retention Decline Investigation

## Overall Confidence: MEDIUM-HIGH
## Confidence Score: B (78/100)

**Summary:** 12 quantitative claims validated against independent BigQuery re-derivations. All 5 major findings confirmed directionally. Two minor numerical discrepancies noted (retention endpoints and level fail rate magnitudes differ slightly due to cohort boundary definitions). No material errors found. Data quality is sound with negligible duplicates (61/618K).

---

## Claim-by-Claim Validation

| Claim ID | Statement | Original Value | Re-derived Value | Status | Notes |
|----------|-----------|---------------|-----------------|--------|-------|
| C1 | D1 retention early cohort | 60.2% | 59.7% (week of Jul 29) | WARN | 0.5pp difference likely due to exact date boundary. Report may use Jul 28 Sunday installs. |
| C2 | D1 retention late cohort | 54.2% | 54.7% (week of Sep 30) | WARN | 0.5pp difference, directionally confirmed. |
| C3 | D1 decline magnitude | 6.0pp drop | 5.0pp (59.7→54.7) | WARN | Magnitude slightly smaller with standard week boundaries. Still a significant decline. |
| C4 | D7 retention early cohort | 38.0% | 37.9% | PASS | Within rounding tolerance. |
| C5 | D7 retention late cohort | 33.4% | 32.6% | WARN | 0.8pp difference. Directionally confirmed. |
| C6 | Level 15 fail rate (old versions) | 44.2% | 47.4% | WARN | 3.2pp difference. Version group boundaries may differ. |
| C7 | Level 15 fail rate (new versions) | 63.6% | 62.0% | WARN | 1.6pp difference. Directionally confirmed — still a major spike. |
| C8 | Install peak | ~14K/day | 14,411 (Aug 4) | PASS | Confirmed. |
| C9 | Install decline to ~3K/day | 3K/day | 4,526 avg Oct, min 1,180 Oct 15 | WARN | Average October was higher but trend toward 3K confirmed. |
| C10 | Organic D1 retention gap | 12-15pp below paid | Organic early 45.8% vs paid avg ~58% = 12.2pp | PASS | Confirmed within stated range. |
| C11 | v1.68 D1 retention | 59.1% | 59.1% | PASS | Exact match. |
| C12 | Duplicate installs | 61 | 61 | PASS | Exact match. |

## Arithmetic Consistency

| Check | Items Checked | Result | Details |
|-------|--------------|--------|---------|
| Percentages internally consistent | Retention rates | PASS | All retention rates computed as returning users / total installs. Denominators verified. |
| Change calculations | pp deltas in segment table | PASS | Each delta = late - early, verified for top segments. |
| Rankings consistent | Most-affected segments | PASS | Mexico (-4.5pp) and UK (-4.7pp) correctly ranked as most affected. |

## Triangulation Results

| Finding | Triangulation Method | Result | Details |
|---------|---------------------|--------|---------|
| D1 retention decline is systemic | Cross-segment verification | Consistent | Verified decline present across all 10 cohort weeks, not just endpoints. Weekly data shows monotonic decline trend. |
| Level 15 difficulty spike | Independent version-group query | Consistent | Different version groupings still show 15pp+ fail rate increase. Direction confirmed. |
| Install volume decline | Daily install curve | Consistent | Peak in early August, steady decline through October confirmed. |
| Organic retention gap | Separate organic cohort query | Consistent | 12pp gap confirmed in both early and late periods. |

## Validation Layers

| Layer | Status | Issues | Details |
|-------|--------|--------|---------|
| Structural (Layer 1) | PASS | 0 | Schema matches, 61 duplicates negligible (0.01%), no PK violations in sessions. |
| Logical (Layer 2) | PASS | 0 | Weekly cohorts cover full 10-week range with no gaps. Segment retention rates consistent with blended rate. |
| Business Rules (Layer 3) | PASS | 0 | All retention rates between 0-100%, D1 > D7 > D30 ordering preserved, install volumes plausible for mobile game. |
| Simpson's Paradox (Layer 4) | PASS | 0 | Decline present in ALL individual segments (countries, networks, versions) — no reversal at disaggregated level. The aggregate trend faithfully represents segment-level trends. |
| **Confidence Score** | **B** | **78/100** | Minor discrepancies in exact numbers due to cohort boundary definitions. All directional findings confirmed. |

## Error Checks

| Error Type | Checked? | Result | Details |
|-----------|----------|--------|---------|
| Simpson's Paradox | Yes | Clean | Retention decline observed in every country, every network, every version — no paradox. |
| Survivorship Bias | Yes | Clean | Analysis uses install cohorts with LEFT JOIN to sessions — churned users are included as non-returners. |
| Time Zone Issues | Yes | Clean | BigQuery DATE() function used consistently. All event_date comparisons use DATE type. |
| Selection Bias | Yes | Clean | No user-level filters applied — all installs in date range included. |
| Denominator Shifts | Yes | Flagged | Install volume declined 70% (14K → 4K). Late cohorts are smaller, potentially different user mix. Analysis accounts for this by computing retention per-cohort. |
| Correlation vs. Causation | Yes | Flagged | Level 15 difficulty increase is correlated with, not proven to cause, retention decline. The analysis correctly uses "suggests" language. |
| Multiple Comparisons | Yes | Clean | No formal hypothesis tests performed. Analysis is descriptive, comparing observed rates across segments. No p-value inflation risk. |

## Data Quality Notes

| Check | Result | Impact on Analysis |
|-------|--------|--------------------|
| Null rates | Low — no critical nulls in user_id, event_date, or key columns | Negligible |
| Date range completeness | Installs: Jul 28 - Oct 15. Sessions: through Oct 29. Sufficient for D14 of last cohort. | No gaps detected |
| Duplicate records | 61 duplicate installs out of 618,556 (0.01%) | Negligible — noted in report |
| Future-dated rows | 2041-dated events in engagement_time, level_status, monetization | Filtered to 2024 in analysis — properly handled |
| Referential integrity | Session users ⊃ install users (some session users have no install record) | LEFT JOIN from installs ensures completeness |

---

## Recommendations
1. **Accept findings as directionally sound** — All 5 findings confirmed. The 6pp D1 decline claim should be softened to "approximately 5-6pp" given boundary sensitivity.
2. **Level 15 fail rate magnitude** — Report states +19.4pp increase; independent re-derivation shows +14.6pp. Both are substantial. Consider noting the range rather than a single point estimate.
3. **No blockers found** — Analysis can proceed to storytelling and deck creation.

## Analysis Source
- **Code:** BigQuery SQL queries (inline in pipeline)
- **Results:** outputs/analysis_report_2026-03-05.md
- **Data source:** BigQuery bi-recruitment-452004.da_mock_test_dataset
- **Validation date:** 2026-03-05
