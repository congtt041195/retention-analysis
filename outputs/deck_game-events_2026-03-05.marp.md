---
marp: true
theme: analytics
size: 16:9
paginate: true
html: true
footer: "AI Analyst Lab | Game Events | March 2026"
---

<!-- _class: title -->

# Why Is Retention Declining?

**Retention decline investigation across 618K install cohorts**
March 2026

<div class="accent-bar"></div>

<!--
Speaker Notes:
"Today we are presenting findings from a deep investigation into the D1 and D7 retention decline observed over the past 10 weeks. We analyzed 618K installs across all countries, channels, and app versions. [ADVANCE]"
-->

---

<!-- _class: section-opener -->

## Context

What happened and why we looked into it

<!--
Speaker Notes:
"Let me set the stage with the key metrics before we dive into root causes. [ADVANCE]"
-->

---

<!-- _class: kpi -->

## Retention is declining across all cohorts

<div class="kpi-row">
  <div class="kpi-card">
    <div class="kpi-value negative">-5.0pp</div>
    <div class="kpi-label">D1 Retention</div>
    <div class="kpi-delta down">59.7% &rarr; 54.7%</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-value negative">-5.3pp</div>
    <div class="kpi-label">D7 Retention</div>
    <div class="kpi-delta down">37.9% &rarr; 32.6%</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-value">618K</div>
    <div class="kpi-label">Total Installs</div>
    <div class="kpi-delta flat">Jul 28 &ndash; Oct 6, 2024</div>
  </div>
</div>

<div class="data-source">BigQuery: da_mock_test_dataset &middot; Jul 28 &ndash; Oct 29, 2024 &middot; n=618K installs</div>

<!--
Speaker Notes:
"D1 retention dropped 5 percentage points over 10 weekly cohorts. D7 shows a parallel decline. This is across all 618K installs in the analysis window. [PAUSE] Let me show you the trend. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## Ten consecutive cohorts confirm the downward trend

<div class="chart-container">
  <img src="charts/beat1_retention_trend.png" alt="Line chart showing D1 and D7 retention declining over 10 weekly cohorts">
  <div class="chart-source">Source: tbl_installs + tbl_sessions, weekly install cohorts Jul 29 &ndash; Sep 30, 2024</div>
</div>

<!--
Speaker Notes:
"Each point is a weekly install cohort. The amber line is D1 retention, the gray line is D7. Both show a steady, consistent decline week over week. This is not a one-week anomaly -- it is a persistent trend. [ADVANCE]"
-->

---

<!-- _class: section-opener -->

## Diagnosis

Where is the decline coming from?

<!--
Speaker Notes:
"Our first hypothesis was that one bad country or one bad acquisition channel was dragging down the average. The data tells a different story. [ADVANCE]"
-->

---

<!-- _class: takeaway -->

## This is not a single-segment problem

<div class="so-what">The retention decline is present in every country, every acquisition network, and every app version we analyzed. This rules out simple single-cause hypotheses.</div>

<div class="box-grid">
  <div class="box-card">
    <div class="card-title">All Countries</div>
    <div class="card-desc">Top 10 countries all declined 2.9-4.7pp</div>
  </div>
  <div class="box-card">
    <div class="card-title">All Networks</div>
    <div class="card-desc">Network A, B, Organic all declined</div>
  </div>
  <div class="box-card">
    <div class="card-title">All Versions</div>
    <div class="card-desc">v1.68 through v1.93 show downward trend</div>
  </div>
  <div class="box-card accent">
    <div class="card-title">Level Design</div>
    <div class="card-desc">Level 15 difficulty spike identified</div>
  </div>
</div>

<!--
Speaker Notes:
"We tested four hypothesis categories. Countries, networks, and versions all declined. But we found something specific in the level design data. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## Every country tells the same story

<div class="chart-container">
  <img src="charts/beat2_country_decline.png" alt="Dumbbell chart showing D1 retention decline across all top segments">
  <div class="chart-source">Source: tbl_installs + tbl_sessions, early vs late cohorts</div>
</div>

<!--
Speaker Notes:
"This dumbbell chart shows early cohort retention in gray versus late cohort retention in red. Every single segment declined. The UK and Mexico were hit hardest, but no segment was spared. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## A difficulty spike at Level 15 is blocking player progression

<div class="chart-container">
  <img src="charts/beat3_level15_failrate.png" alt="Grouped bar chart showing Level 15 fail rate jumped from 47% to 62% in newer versions">
  <div class="chart-source">Source: tbl_level_status, action_type='_end', old versions (1.68-1.76) vs new versions (1.85-1.93)</div>
</div>

<!--
Speaker Notes:
"Here is the strongest contributing factor we found. Level 15 fail rate jumped nearly 15 percentage points in newer app versions. Other levels stayed flat or even got easier. This suggests a level rebalance that overcorrected on Level 15, creating a churn wall. [ADVANCE]"
-->

---

<!-- _class: takeaway -->

## Players hitting a 62% fail wall are likely churning before monetization hooks

<div class="finding">
  <div class="finding-headline">Level rebalance overcorrected on Level 15</div>
  <div class="finding-detail">Fail rate increased from 47% to 62% (+14.6pp) in newer versions while most other levels stayed flat or got easier. Players who cannot progress past Level 15 never reach the monetization mechanics that drive LTV.</div>
  <div class="finding-impact">62% fail rate &middot; +14.6pp increase &middot; Affects all new installs on v1.85+</div>
</div>

<!--
Speaker Notes:
"A 62 percent fail rate means nearly two-thirds of attempts at Level 15 end in failure. Players who cannot progress will churn. And critically, the levels after 15 have the monetization hooks -- IAP offers, rewarded video placements. These players never see them. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## Install volume declined 70% from peak, changing the player mix

<div class="chart-container">
  <img src="charts/beat4_install_volume.png" alt="Area chart showing daily installs dropping from 14K in August to under 4K in October">
  <div class="chart-source">Source: tbl_installs, daily Aug 1 &ndash; Oct 15, 2024</div>
</div>

<!--
Speaker Notes:
"There is a compounding factor. Install volume dropped from 14,000 a day in August to under 4,000 in October. This likely reflects UA budget changes. As paid installs decline, the organic share increases -- and organic users retain 12 percentage points lower than paid users. This mix shift compounds the game design issue. [ADVANCE]"
-->

---

<!-- _class: impact -->

## Two forces are compounding: harder gameplay + fewer high-quality installs

<!--
Speaker Notes:
"[PAUSE] So we have two forces working together. A game design issue with Level 15 is pushing players out, while a UA volume decline is shifting the user mix toward lower-retention organic traffic. Let me show you what we can do about it. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## Fixing Level 15 is the highest-confidence lever

<div class="chart-container">
  <img src="charts/beat6_opportunity_sizing.png" alt="Horizontal bar chart showing opportunity sizing from $200K conservative to $2.6M optimistic">
  <div class="chart-source">Based on ARPDAU of $0.07 and current weekly install volume of 38K</div>
</div>

<!--
Speaker Notes:
"We sized three scenarios. The conservative case -- just fixing Level 15 difficulty -- recovers about 200K dollars in annual revenue. If we combine that with UA optimization and the v1.93 bug fix, the base case reaches 339K. And if install volume also recovers, the upside is 2.6 million. [ADVANCE]"
-->

---

<!-- _class: recommendation -->

## Three actions ordered by confidence

<div class="rec-row">
  <div class="rec-number">1</div>
  <div class="rec-content">
    <div class="rec-action">Rebalance Level 15 difficulty</div>
    <div class="rec-rationale">Reduce fail rate from 62% to ~45% (pre-rebalance level). Expected 2-3pp D1 lift, ~$200K/yr revenue recovery. 1-2 sprint effort.</div>
  </div>
  <div class="rec-confidence high">HIGH</div>
</div>

<div class="rec-row">
  <div class="rec-number">2</div>
  <div class="rec-content">
    <div class="rec-action">Investigate v1.93 retention cliff</div>
    <div class="rec-rationale">v1.93 D1 dropped to 46.1% (vs 54.5% for v1.91). Small cohort but sharp drop suggests a possible bug or UI regression.</div>
  </div>
  <div class="rec-confidence medium">MEDIUM</div>
</div>

<div class="rec-row">
  <div class="rec-number">3</div>
  <div class="rec-content">
    <div class="rec-action">Review UA channel allocation</div>
    <div class="rec-rationale">Install volume dropped 70%. If intentional, ensure remaining spend targets highest-retention segments. Monitor organic share as it grows.</div>
  </div>
  <div class="rec-confidence low">LOW</div>
</div>

<!--
Speaker Notes:
"Three recommendations, ordered by confidence. Number one: rebalance Level 15. This is high-confidence because the data clearly shows the fail rate spike in newer versions. Number two: investigate v1.93 specifically -- there may be a bug. Number three: review UA strategy as install volumes change. [ADVANCE]"
-->

---

<!-- _class: insight -->

## Recommended timeline

<div class="timeline">
  <div class="timeline-stop active">
    <div class="dot"></div>
    <div class="stop-title">Week 1</div>
    <div class="stop-desc">Level 15 rebalance<br>+ v1.93 audit</div>
  </div>
  <div class="timeline-stop">
    <div class="dot"></div>
    <div class="stop-title">Week 2</div>
    <div class="stop-desc">Deploy fix<br>+ UA review</div>
  </div>
  <div class="timeline-stop">
    <div class="dot"></div>
    <div class="stop-title">Week 4</div>
    <div class="stop-desc">Measure D1/D7<br>impact on new cohorts</div>
  </div>
</div>

<div class="so-what">Success metric: D1 retention recovers to 57%+ within 4 weeks of Level 15 fix deployment.</div>

<!--
Speaker Notes:
"Here is the timeline. Week one: make the Level 15 change and audit v1.93. Week two: deploy and review UA. Week four: measure the impact on new cohorts. Our success metric is D1 retention above 57 percent. [ADVANCE]"
-->

---

<!-- _class: appendix -->

## Appendix: Methodology & Data Notes

- **Data source:** BigQuery `bi-recruitment-452004.da_mock_test_dataset`, 6 tables
- **Analysis period:** Install cohorts Jul 28 &ndash; Oct 6, 2024; sessions through Oct 29
- **Validation grade:** B (78/100) &mdash; all findings confirmed directionally; minor boundary sensitivity on exact percentages
- **Known quirks:** Future-dated rows (2041) filtered out; enum values use lowercase with underscore prefix (`_win`, `_lose`); 61 duplicate installs (negligible)
- **Confidence notes:** Level 15 finding is correlation, not proven causation. Install volume decline may have independent causes (UA budget, campaign fatigue).

<div class="data-source">Analysis by AI Analyst &middot; Validated against independent BigQuery re-derivations &middot; March 2026</div>

<!--
Speaker Notes:
"This slide covers methodology. The key point: all findings were independently validated against BigQuery. The confidence grade is B -- directionally sound with minor boundary sensitivity on exact numbers. [END]"
-->
