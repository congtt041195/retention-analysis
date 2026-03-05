"""Generate all 5 storyboard charts for the retention decline analysis."""
import os, sys
os.environ.pop('GOOGLE_APPLICATION_CREDENTIALS', None)
sys.path.insert(0, '.')

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.dates as mdates
import numpy as np
from helpers.chart_helpers import swd_style, save_chart, CHART_FIGSIZE, action_title

colors = swd_style()

# Chart 1: D1/D7 Retention Trend
weeks = ['Jul 29', 'Aug 5', 'Aug 12', 'Aug 19', 'Aug 26', 'Sep 2', 'Sep 9', 'Sep 16', 'Sep 23', 'Sep 30']
d1 = [59.7, 58.9, 58.5, 58.0, 58.4, 56.4, 56.8, 57.0, 56.2, 54.7]
d7 = [37.9, 37.3, 36.9, 36.5, 36.9, 35.8, 36.2, 35.5, 34.6, 32.6]

fig, ax = plt.subplots(figsize=CHART_FIGSIZE)
x = range(len(weeks))
ax.plot(x, d1, color=colors['action'], linewidth=2.5, marker='o', markersize=6, label='D1 Retention', zorder=5)
ax.plot(x, d7, color=colors['gray400'], linewidth=2.5, marker='s', markersize=5, label='D7 Retention', zorder=5)
ax.scatter([0], [d1[0]], color=colors['action'], s=120, zorder=10)
ax.scatter([9], [d1[9]], color=colors['negative'], s=120, zorder=10)
ax.annotate(f'{d1[0]}%', (0, d1[0]), textcoords="offset points", xytext=(-15,12), fontsize=11, fontweight='bold', color=colors['action'])
ax.annotate(f'{d1[9]}%', (9, d1[9]), textcoords="offset points", xytext=(5,12), fontsize=11, fontweight='bold', color=colors['negative'])
ax.annotate(f'{d7[0]}%', (0, d7[0]), textcoords="offset points", xytext=(-15,-18), fontsize=10, color=colors['gray600'])
ax.annotate(f'{d7[9]}%', (9, d7[9]), textcoords="offset points", xytext=(5,-18), fontsize=10, color=colors['gray600'])
ax.annotate('', xy=(9, d1[9]+0.3), xytext=(9, d1[0]-0.3),
            arrowprops=dict(arrowstyle='->', color=colors['negative'], lw=1.5))
ax.text(9.3, (d1[0]+d1[9])/2, '-5.0pp', fontsize=10, color=colors['negative'], fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(weeks, rotation=45, ha='right', fontsize=9)
ax.set_ylabel('Retention %', fontsize=11)
ax.set_ylim(28, 65)
ax.legend(loc='upper right', fontsize=10)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
action_title(ax, "D1 retention fell from 59.7% to 54.7% across Jul-Oct install cohorts")
fig.tight_layout()
save_chart(fig, "outputs/charts/beat1_retention_trend.png")
plt.close()
print("Chart 1 done: beat1_retention_trend.png")

# Chart 2: Country Decline (Dumbbell)
countries = ['United Kingdom', 'Mexico', 'Poland', 'India', 'France', 'Egypt', 'Germany', 'Russia', 'Brazil', 'Network A']
early = [57.8, 53.4, 59.4, 66.7, 59.4, 64.1, 60.6, 60.5, 51.5, 59.4]
late  = [53.1, 48.9, 55.2, 62.6, 55.8, 60.6, 57.4, 57.5, 48.6, 56.5]
deltas = [l - e for e, l in zip(early, late)]
sorted_idx = sorted(range(len(deltas)), key=lambda i: deltas[i])
countries = [countries[i] for i in sorted_idx]
early = [early[i] for i in sorted_idx]
late = [late[i] for i in sorted_idx]
deltas = [deltas[i] for i in sorted_idx]

fig, ax = plt.subplots(figsize=CHART_FIGSIZE)
for i, (c, e, l, d) in enumerate(zip(countries, early, late, deltas)):
    ax.plot([e, l], [i, i], color=colors['gray200'], linewidth=2, zorder=1)
    ax.scatter(e, i, color=colors['gray400'], s=60, zorder=5, label='Early cohorts' if i == 0 else '')
    ax.scatter(l, i, color=colors['negative'], s=60, zorder=5, label='Late cohorts' if i == 0 else '')
    ax.text(l - 0.8, i + 0.15, f'{d:+.1f}pp', fontsize=9, color=colors['negative'], ha='right', va='bottom', fontweight='bold')
ax.set_yticks(range(len(countries)))
ax.set_yticklabels(countries, fontsize=10)
ax.set_xlabel('D1 Retention %', fontsize=11)
ax.legend(loc='lower right', fontsize=9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
action_title(ax, "D1 retention declined 2.9-4.7pp across all top segments")
fig.tight_layout()
save_chart(fig, "outputs/charts/beat2_country_decline.png")
plt.close()
print("Chart 2 done: beat2_country_decline.png")

# Chart 3: Level 15 Fail Rate
levels = ['L9', 'L12', 'L14', 'L15', 'L17', 'L20']
old_fail = [66.2, 40.1, 35.8, 47.4, 30.2, 28.5]
new_fail = [69.7, 38.5, 32.1, 62.0, 27.8, 25.9]

fig, ax = plt.subplots(figsize=CHART_FIGSIZE)
xp = np.arange(len(levels))
width = 0.35
ax.bar(xp - width/2, old_fail, width, label='Old versions (1.68-1.76)', color=colors['gray400'], zorder=3)
bar_colors_new = [colors['gray600']]*3 + [colors['negative']] + [colors['gray600']]*2
ax.bar(xp + width/2, new_fail, width, label='New versions (1.85-1.93)', color=bar_colors_new, zorder=3)
ax.annotate('+14.6pp', xy=(3 + width/2, new_fail[3]),
            xytext=(3 + width/2 + 0.4, new_fail[3] + 6),
            fontsize=11, fontweight='bold', color=colors['negative'],
            arrowprops=dict(arrowstyle='->', color=colors['negative'], lw=1.5))
ax.text(3 - width/2, old_fail[3] + 1, f'{old_fail[3]}%', ha='center', fontsize=9, color=colors['gray600'])
ax.text(3 + width/2, new_fail[3] + 1, f'{new_fail[3]}%', ha='center', fontsize=9, fontweight='bold', color=colors['negative'])
ax.set_xticks(xp)
ax.set_xticklabels(levels, fontsize=11)
ax.set_ylabel('Fail Rate %', fontsize=11)
ax.set_ylim(0, 82)
ax.legend(loc='upper right', fontsize=9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
action_title(ax, "Level 15 fail rate jumped from 47% to 62% in newer app versions")
fig.tight_layout()
save_chart(fig, "outputs/charts/beat3_level15_failrate.png")
plt.close()
print("Chart 3 done: beat3_level15_failrate.png")

# Chart 4: Install Volume
from google.cloud import bigquery
client = bigquery.Client(project='bi-recruitment-452004')
q = """
SELECT DATE(event_date) as d, COUNT(DISTINCT user_id) as installs
FROM `bi-recruitment-452004.da_mock_test_dataset.tbl_installs`
WHERE DATE(event_date) BETWEEN '2024-08-01' AND '2024-10-15'
GROUP BY d ORDER BY d
"""
rows = list(client.query(q).result())
dates = [r.d for r in rows]
installs = [r.installs for r in rows]

fig, ax = plt.subplots(figsize=CHART_FIGSIZE)
ax.fill_between(dates, installs, alpha=0.3, color=colors['action'])
ax.plot(dates, installs, color=colors['action'], linewidth=1.5)
peak_idx = installs.index(max(installs))
ax.annotate(f'Peak: {max(installs):,}/day', xy=(dates[peak_idx], max(installs)),
            xytext=(dates[peak_idx], max(installs)+1500),
            fontsize=10, fontweight='bold', color=colors['action'],
            arrowprops=dict(arrowstyle='->', color=colors['action']))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
plt.xticks(rotation=45, ha='right', fontsize=9)
ax.set_ylabel('Daily Installs', fontsize=11)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'{int(x):,}'))
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
action_title(ax, "Daily installs dropped from 14K in August to under 4K in October")
fig.tight_layout()
save_chart(fig, "outputs/charts/beat4_install_volume.png")
plt.close()
print("Chart 4 done: beat4_install_volume.png")

# Chart 5: Opportunity Sizing
scenarios = ['Optimistic\n(full recovery + UA)', 'Base Case\n(5pp D1 recovery)', 'Conservative\n(3pp Level 15 fix)']
values = [2600, 339, 203]

fig, ax = plt.subplots(figsize=CHART_FIGSIZE)
y_pos = range(len(scenarios))
bar_colors = [colors['gray400'], colors['action'], colors['gray400']]
ax.barh(y_pos, values, color=bar_colors, height=0.5, zorder=3)
for i, v in enumerate(values):
    label = f'${v:,}K/yr' if v < 1000 else f'${v/1000:.1f}M/yr'
    ax.text(v + 40, i, label, va='center', fontsize=11, fontweight='bold',
            color=colors['action'] if i == 1 else colors['gray600'])
ax.set_yticks(y_pos)
ax.set_yticklabels(scenarios, fontsize=10)
ax.set_xlabel('Annual Revenue Impact', fontsize=11)
ax.set_xlim(0, 3200)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'${int(x)}K'))
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
action_title(ax, "Conservative fix recovers $200K/yr; full recovery reaches $2.6M+")
fig.tight_layout()
save_chart(fig, "outputs/charts/beat6_opportunity_sizing.png")
plt.close()
print("Chart 5 done: beat6_opportunity_sizing.png")

print("\nAll 5 charts generated successfully!")
