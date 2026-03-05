"""Deep-dive queries for the retention decline report."""
import os
os.environ.pop('GOOGLE_APPLICATION_CREDENTIALS', None)
from google.cloud import bigquery
client = bigquery.Client(project='bi-recruitment-452004')

results = {}

def run(label, sql):
    print(f"\n{'='*60}")
    print(f"  {label}")
    print(f"{'='*60}")
    try:
        rows = list(client.query(sql).result())
        for r in rows:
            print(dict(r))
        results[label] = rows
        return rows
    except Exception as e:
        print(f"ERROR: {e}")
        return []

# ── Section 1: Data Overview ──

run("Q1: Table row counts", """
SELECT 'tbl_installs' as tbl, COUNT(*) as row_count FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
UNION ALL
SELECT 'tbl_sessions', COUNT(*) FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_sessions`
UNION ALL
SELECT 'tbl_level_status', COUNT(*) FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_level_status`
UNION ALL
SELECT 'tbl_monetization', COUNT(*) FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_monetization`
UNION ALL
SELECT 'tbl_engagement_time', COUNT(*) FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_engagement_time`
UNION ALL
SELECT 'tbl_uninstalls', COUNT(*) FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_uninstalls`
""")

run("Q2: Date ranges per table", """
SELECT 'tbl_installs' as tbl, MIN(DATE(event_date)) as min_dt, MAX(DATE(event_date)) as max_dt, COUNT(DISTINCT user_id) as users
FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs` WHERE DATE(event_date) < '2025-01-01'
UNION ALL
SELECT 'tbl_sessions', MIN(DATE(event_date)), MAX(DATE(event_date)), COUNT(DISTINCT user_id)
FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_sessions` WHERE DATE(event_date) < '2025-01-01'
UNION ALL
SELECT 'tbl_uninstalls', MIN(DATE(event_date)), MAX(DATE(event_date)), COUNT(DISTINCT user_id)
FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_uninstalls` WHERE DATE(event_date) < '2025-01-01'
""")

run("Q3: Install duplicates", """
SELECT COUNT(*) as total_rows, COUNT(DISTINCT user_id) as distinct_users,
  COUNT(*) - COUNT(DISTINCT user_id) as duplicate_count
FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
""")

run("Q4: Source network distribution", """
SELECT source_network, COUNT(DISTINCT user_id) as users,
  ROUND(100.0 * COUNT(DISTINCT user_id) / SUM(COUNT(DISTINCT user_id)) OVER(), 1) as pct
FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
GROUP BY source_network ORDER BY users DESC
""")

run("Q5: Top 10 countries by installs", """
SELECT country, COUNT(DISTINCT user_id) as users
FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
GROUP BY country ORDER BY users DESC LIMIT 10
""")

run("Q6: App version distribution", """
SELECT version, COUNT(DISTINCT user_id) as users
FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-06'
GROUP BY version HAVING COUNT(DISTINCT user_id) > 5000
ORDER BY version
""")

# ── Section 2: Retention Analysis ──

run("Q7: Weekly cohort D1/D7/D14 retention", """
WITH installs AS (
  SELECT user_id, DATE(event_date) as install_date,
    DATE_TRUNC(DATE(event_date), WEEK(MONDAY)) as cohort_week
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
  WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-06'
),
sessions AS (
  SELECT DISTINCT user_id, DATE(event_date) as session_date
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_sessions`
  WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-29'
)
SELECT
  i.cohort_week,
  COUNT(DISTINCT i.user_id) as cohort_size,
  ROUND(100.0 * COUNT(DISTINCT CASE WHEN DATE_DIFF(s.session_date, i.install_date, DAY) = 1 THEN i.user_id END) / COUNT(DISTINCT i.user_id), 1) as d1_pct,
  ROUND(100.0 * COUNT(DISTINCT CASE WHEN DATE_DIFF(s.session_date, i.install_date, DAY) = 7 THEN i.user_id END) / COUNT(DISTINCT i.user_id), 1) as d7_pct,
  ROUND(100.0 * COUNT(DISTINCT CASE WHEN DATE_DIFF(s.session_date, i.install_date, DAY) = 14 THEN i.user_id END) / COUNT(DISTINCT i.user_id), 1) as d14_pct
FROM installs i
LEFT JOIN sessions s ON i.user_id = s.user_id
GROUP BY cohort_week
ORDER BY cohort_week
""")

run("Q8: D1 retention by country (early vs late)", """
WITH installs AS (
  SELECT user_id, DATE(event_date) as install_date, country,
    CASE WHEN DATE(event_date) <= '2024-08-25' THEN 'early' ELSE 'late' END as period
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
  WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-06'
),
sessions AS (
  SELECT DISTINCT user_id, DATE(event_date) as session_date
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_sessions`
  WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-29'
),
by_country AS (
  SELECT i.country, i.period,
    COUNT(DISTINCT i.user_id) as cohort_size,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN DATE_DIFF(s.session_date, i.install_date, DAY) = 1 THEN i.user_id END) / COUNT(DISTINCT i.user_id), 1) as d1_pct
  FROM installs i
  LEFT JOIN sessions s ON i.user_id = s.user_id
  GROUP BY i.country, i.period
)
SELECT e.country,
  e.cohort_size as early_size, e.d1_pct as early_d1,
  l.cohort_size as late_size, l.d1_pct as late_d1,
  ROUND(l.d1_pct - e.d1_pct, 1) as delta_pp
FROM by_country e
JOIN by_country l ON e.country = l.country AND e.period = 'early' AND l.period = 'late'
WHERE e.cohort_size > 5000 AND l.cohort_size > 3000
ORDER BY delta_pp ASC
LIMIT 10
""")

run("Q9: D1 retention by source network (early vs late)", """
WITH installs AS (
  SELECT user_id, DATE(event_date) as install_date, source_network,
    CASE WHEN DATE(event_date) <= '2024-08-25' THEN 'early' ELSE 'late' END as period
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
  WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-06'
),
sessions AS (
  SELECT DISTINCT user_id, DATE(event_date) as session_date
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_sessions`
  WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-29'
),
by_network AS (
  SELECT i.source_network, i.period,
    COUNT(DISTINCT i.user_id) as cohort_size,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN DATE_DIFF(s.session_date, i.install_date, DAY) = 1 THEN i.user_id END) / COUNT(DISTINCT i.user_id), 1) as d1_pct
  FROM installs i
  LEFT JOIN sessions s ON i.user_id = s.user_id
  GROUP BY i.source_network, i.period
)
SELECT e.source_network,
  e.cohort_size as early_size, e.d1_pct as early_d1,
  l.cohort_size as late_size, l.d1_pct as late_d1,
  ROUND(l.d1_pct - e.d1_pct, 1) as delta_pp
FROM by_network e
JOIN by_network l ON e.source_network = l.source_network AND e.period = 'early' AND l.period = 'late'
ORDER BY delta_pp ASC
""")

run("Q10: D1 retention by app version", """
WITH installs AS (
  SELECT user_id, DATE(event_date) as install_date, version
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
  WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-06'
),
sessions AS (
  SELECT DISTINCT user_id, DATE(event_date) as session_date
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_sessions`
  WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-29'
)
SELECT
  i.version,
  COUNT(DISTINCT i.user_id) as cohort_size,
  ROUND(100.0 * COUNT(DISTINCT CASE WHEN DATE_DIFF(s.session_date, i.install_date, DAY) = 1 THEN i.user_id END) / COUNT(DISTINCT i.user_id), 1) as d1_pct,
  ROUND(100.0 * COUNT(DISTINCT CASE WHEN DATE_DIFF(s.session_date, i.install_date, DAY) = 7 THEN i.user_id END) / COUNT(DISTINCT i.user_id), 1) as d7_pct
FROM installs i
LEFT JOIN sessions s ON i.user_id = s.user_id
GROUP BY version
HAVING COUNT(DISTINCT i.user_id) > 3000
ORDER BY version
""")

# ── Section 3: Level Analysis ──

run("Q11: Level fail rate by level (old vs new versions)", """
WITH level_attempts AS (
  SELECT
    CAST(l.params_level AS INT64) as level_num,
    l.result,
    CASE
      WHEN i.version BETWEEN '1.68' AND '1.76' THEN 'old'
      WHEN i.version BETWEEN '1.85' AND '1.93' THEN 'new'
    END as version_group
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_level_status` l
  JOIN `bi-recruitment-452004.da_mock_test_dataset.tbl_installs` i ON l.user_id = i.user_id
  WHERE l.action_type = '_end'
    AND l.result IN ('_win', '_lose')
    AND DATE(l.event_date) < '2025-01-01'
    AND SAFE_CAST(l.params_level AS INT64) BETWEEN 1 AND 25
)
SELECT
  level_num,
  SUM(CASE WHEN version_group = 'old' THEN 1 ELSE 0 END) as old_attempts,
  ROUND(100.0 * SUM(CASE WHEN version_group = 'old' AND result = '_lose' THEN 1 ELSE 0 END) /
    NULLIF(SUM(CASE WHEN version_group = 'old' THEN 1 ELSE 0 END), 0), 1) as old_fail_pct,
  SUM(CASE WHEN version_group = 'new' THEN 1 ELSE 0 END) as new_attempts,
  ROUND(100.0 * SUM(CASE WHEN version_group = 'new' AND result = '_lose' THEN 1 ELSE 0 END) /
    NULLIF(SUM(CASE WHEN version_group = 'new' THEN 1 ELSE 0 END), 0), 1) as new_fail_pct,
  ROUND(
    100.0 * SUM(CASE WHEN version_group = 'new' AND result = '_lose' THEN 1 ELSE 0 END) /
      NULLIF(SUM(CASE WHEN version_group = 'new' THEN 1 ELSE 0 END), 0)
    - 100.0 * SUM(CASE WHEN version_group = 'old' AND result = '_lose' THEN 1 ELSE 0 END) /
      NULLIF(SUM(CASE WHEN version_group = 'old' THEN 1 ELSE 0 END), 0)
  , 1) as delta_pp
FROM level_attempts
WHERE version_group IS NOT NULL
GROUP BY level_num
HAVING old_attempts > 1000 AND new_attempts > 1000
ORDER BY level_num
""")

# ── Section 4: Install Volume & DAU ──

run("Q12: Daily installs and DAU", """
WITH daily_installs AS (
  SELECT DATE(event_date) as dt, COUNT(DISTINCT user_id) as new_installs
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
  WHERE DATE(event_date) BETWEEN '2024-08-01' AND '2024-10-15'
  GROUP BY dt
),
daily_active AS (
  SELECT DATE(event_date) as dt, COUNT(DISTINCT user_id) as dau
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_sessions`
  WHERE DATE(event_date) BETWEEN '2024-08-01' AND '2024-10-15'
  GROUP BY dt
)
SELECT
  DATE_TRUNC(i.dt, WEEK(MONDAY)) as week_start,
  ROUND(AVG(i.new_installs)) as avg_daily_installs,
  ROUND(AVG(d.dau)) as avg_dau,
  MIN(i.new_installs) as min_installs,
  MAX(i.new_installs) as max_installs
FROM daily_installs i
JOIN daily_active d ON i.dt = d.dt
GROUP BY week_start
ORDER BY week_start
""")

# ── Section 5: Monetization ──

run("Q13: ARPDAU and revenue by month", """
WITH dau AS (
  SELECT DATE_TRUNC(DATE(event_date), MONTH) as month, DATE(event_date) as dt, COUNT(DISTINCT user_id) as dau
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_sessions`
  WHERE DATE(event_date) BETWEEN '2024-08-01' AND '2024-10-29'
  GROUP BY month, dt
),
revenue AS (
  SELECT DATE_TRUNC(DATE(event_date), MONTH) as month, DATE(event_date) as dt, SUM(CAST(value AS FLOAT64)) as daily_rev
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_monetization`
  WHERE DATE(event_date) BETWEEN '2024-08-01' AND '2024-10-29'
  GROUP BY month, dt
)
SELECT
  d.month,
  ROUND(AVG(d.dau)) as avg_dau,
  ROUND(SUM(r.daily_rev), 2) as total_rev,
  ROUND(AVG(r.daily_rev / d.dau), 4) as arpdau
FROM dau d
JOIN revenue r ON d.dt = r.dt
GROUP BY d.month
ORDER BY d.month
""")

run("Q14: Revenue by monet_type", """
SELECT monet_type,
  COUNT(*) as events,
  ROUND(SUM(CAST(value AS FLOAT64)), 2) as total_revenue,
  ROUND(AVG(CAST(value AS FLOAT64)), 4) as avg_per_event
FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_monetization`
WHERE DATE(event_date) BETWEEN '2024-08-01' AND '2024-10-29'
GROUP BY monet_type
ORDER BY total_revenue DESC
""")

# ── Section 6: Uninstall Analysis ──

run("Q15: Uninstall rate by weekly cohort", """
WITH installs AS (
  SELECT user_id, DATE_TRUNC(DATE(event_date), WEEK(MONDAY)) as cohort_week
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
  WHERE DATE(event_date) BETWEEN '2024-07-28' AND '2024-10-06'
),
uninstalls AS (
  SELECT DISTINCT user_id
  FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_uninstalls`
  WHERE DATE(event_date) < '2025-01-01'
)
SELECT
  i.cohort_week,
  COUNT(DISTINCT i.user_id) as cohort_size,
  COUNT(DISTINCT u.user_id) as uninstalled,
  ROUND(100.0 * COUNT(DISTINCT u.user_id) / COUNT(DISTINCT i.user_id), 1) as uninstall_pct
FROM installs i
LEFT JOIN uninstalls u ON i.user_id = u.user_id
GROUP BY cohort_week
ORDER BY cohort_week
""")

print("\n\nAll queries complete.")
