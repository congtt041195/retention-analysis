# Storyboard: Retention Decline Investigation
**Dataset:** game-events
**Context:** stakeholder readout
**Audience:** senior stakeholders
**Arc:** Context → Tension → Resolution

---

## Beat 1: Context — The Retention Health Check
**Narrative role:** Set the stage. Show D1 retention over 10 weekly cohorts to establish the decline.
**Key data:** D1 retention dropped from 59.7% (Jul 29 cohort) to 54.7% (Sep 30 cohort). D7 followed from 37.9% to 32.6%.
**Slides:**
  - slide 1:
    - type: kpi
    - headline: "Retention is declining across all cohorts"
    - chart_title: n/a
    - components: kpi-row with D1 (-5pp), D7 (-5.3pp), installs (618K total)
  - slide 2:
    - type: chart-full
    - headline: "Ten consecutive weekly cohorts show a steady decline"
    - chart_title: "D1 retention fell from 59.7% to 54.7% across Jul-Oct install cohorts"
    - chart_spec:
      - type: line
      - x: cohort_week (10 weeks)
      - y: d1_retention_pct, d7_retention_pct
      - highlight: first and last cohort points
      - annotation: "-5pp D1" arrow from first to last
    - output_name: beat1_retention_trend

---

## Beat 2: Tension — The Decline Is Everywhere
**Narrative role:** Rule out simple explanations. The decline isn't one bad country or one bad channel — it's systemic.
**Key data:** All top 10 countries declined 2.9-4.7pp. All networks declined. All versions show downward trend.
**Slides:**
  - slide 3:
    - type: takeaway
    - headline: "This isn't a single-segment problem"
    - components: so-what box + box-grid showing 4 hypothesis categories (Country, Network, Version, Level Design) — all show decline
  - slide 4:
    - type: chart-full
    - headline: "Every country tells the same story"
    - chart_title: "D1 retention declined 2.9-4.7pp across all top 10 countries"
    - chart_spec:
      - type: horizontal_bar (slope/dumbbell)
      - categories: top 10 countries
      - values: early D1 vs late D1
      - highlight: largest declines (UK -4.7pp, Mexico -4.5pp)
      - color: gray for dots, red for decline arrows
    - output_name: beat2_country_decline

---

## Beat 3: Tension Deepens — The Level 15 Wall
**Narrative role:** Reveal the strongest contributing factor. Level 15 fail rate spiked in newer versions.
**Key data:** Level 15 fail rate: 47.4% (old versions) → 62.0% (new versions) = +14.6pp increase.
**Slides:**
  - slide 5:
    - type: chart-full
    - headline: "A difficulty spike at Level 15 is blocking player progression"
    - chart_title: "Level 15 fail rate jumped from 47% to 62% in newer app versions"
    - chart_spec:
      - type: grouped_bar
      - x: level numbers (9, 12, 14, 15, 17, 20)
      - y: fail_rate for old vs new versions
      - highlight: level 15 bar (red)
      - annotation: "+14.6pp" callout on level 15
    - output_name: beat3_level15_failrate
  - slide 6:
    - type: takeaway
    - headline: "Players hitting a 62% fail wall are likely churning before monetization hooks"
    - components: finding card with "Level rebalance overcorrected" headline + impact line

---

## Beat 4: Context — The UA Volume Shift
**Narrative role:** Show the compounding factor. Install volumes dropped, changing the user mix.
**Key data:** Installs peaked ~14K/day (Aug), declined to ~3-4K/day (Oct). Organic users have 12pp lower D1 retention.
**Slides:**
  - slide 7:
    - type: chart-full
    - headline: "Install volume declined 70% from peak, changing the player mix"
    - chart_title: "Daily installs dropped from 14K in August to 3-4K in October"
    - chart_spec:
      - type: area
      - x: date (daily, Aug 1 - Oct 15)
      - y: daily_installs
      - highlight: peak in early August, annotation at October low
    - output_name: beat4_install_volume

---

## Beat 5: Breathing — The Pivotal Question
**Narrative role:** Pacing break. Transition from diagnosis to action.
**Slides:**
  - slide 8:
    - type: impact
    - headline: "Two forces are compounding: harder gameplay + fewer high-quality installs"

---

## Beat 6: Resolution — The Fix and Its Value
**Narrative role:** Present the recommendation with business case.
**Key data:** Level 15 fix could recover 2-3pp D1. Conservative estimate: $135-200K annual revenue.
**Slides:**
  - slide 9:
    - type: chart-full
    - headline: "Fixing Level 15 is the highest-confidence lever"
    - chart_title: "Conservative fix recovers $135-200K/year; full recovery reaches $339K+"
    - chart_spec:
      - type: horizontal_bar
      - categories: Conservative (3pp), Base (5pp), Optimistic (full recovery)
      - values: annual revenue impact ($203K, $339K, $2.6M)
      - highlight: base case bar
    - output_name: beat6_opportunity_sizing
  - slide 10:
    - type: recommendation
    - headline: "Three actions ordered by confidence"
    - components: rec-row items:
      1. HIGH: Rebalance Level 15 difficulty (reduce fail rate from 62% to ~45%)
      2. MEDIUM: Investigate v1.93 retention cliff (46.1% D1 vs 54.5% for v1.91)
      3. LOW: Review UA channel allocation as organic share grows

---

## Beat 7: Resolution — Next Steps
**Narrative role:** Close with timeline and accountability.
**Slides:**
  - slide 11:
    - type: insight
    - headline: "Recommended timeline"
    - components: timeline with 3 stops (Week 1: Level 15 rebalance, Week 2: v1.93 audit, Week 4: Measure D1 impact)

---

## Beat 8: Appendix
**Slides:**
  - slide 12:
    - type: appendix
    - headline: "Methodology & Data Notes"
    - content: Data source, date ranges, validation grade (B), known quirks

---

## Chart Inventory

| Output Name | Beat | Type | Slide Class |
|------------|------|------|-------------|
| beat1_retention_trend | 1 | line | chart-full |
| beat2_country_decline | 2 | horizontal_bar/dumbbell | chart-full |
| beat3_level15_failrate | 3 | grouped_bar | chart-full |
| beat4_install_volume | 4 | area | chart-full |
| beat6_opportunity_sizing | 6 | horizontal_bar | chart-full |

**Total slides:** 12 (within 8-22 range)
**Breathing slides:** 1 (slide 8, after 4 content slides) — R6 compliant
**HTML components used:** kpi-row, so-what, box-grid, finding, chart-container, rec-row, timeline, data-source (8 types — R10 compliant)
