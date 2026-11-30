"""Academic Performance Dashboard: KPI cards + six charts + insights in one image and one HTML page."""
import os
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import pandas_analysis as pa
import visualizations as viz
from config import CHART_DIR, DASHBOARD_PNG, ROOT


def build_dashboard(df, path=DASHBOARD_PNG):
    s = pa.summary(df)
    fig = plt.figure(figsize=(18, 13), facecolor="#f4f6fa")
    fig.suptitle("Academic Performance Dashboard", fontsize=24, fontweight="bold", y=0.985)

    cards = [("Total students", f"{s['total_students']}"), ("Average marks", f"{s['average_marks']}"),
             ("Highest scorer", f"{s['highest_scorer']}\n({s['highest_average']})"),
             ("Avg attendance", f"{s['average_attendance']}%"), ("Pass rate", f"{s['pass_percentage']}%"),
             ("Need support", f"{s['needs_support']}")]
    for i, (label, value) in enumerate(cards):
        ax = fig.add_axes([0.03 + i * 0.1600, 0.865, 0.15, 0.085])
        ax.set_facecolor("white"); ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_color("#c9d1e0")
        ax.text(0.5, 0.68, value, ha="center", va="center", fontsize=16 if "\n" not in value else 12,
                fontweight="bold", color="#1b3a6b")
        ax.text(0.5, 0.17, label, ha="center", va="center", fontsize=10, color="#555")

    grid = fig.add_gridspec(2, 3, left=0.10, right=0.97, top=0.82, bottom=0.25, hspace=0.38, wspace=0.28)
    for (r, c), fn in zip([(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)],
                          [viz.subject_bar, viz.grade_count_plot, viz.grade_pie,
                           viz.semester_line, viz.attendance_comparison, viz.average_histogram]):
        fn(df, ax=fig.add_subplot(grid[r, c]))

    ax = fig.add_axes([0.03, 0.02, 0.94, 0.195]); ax.axis("off")
    ax.text(0, 1, "Academic insights", fontsize=14, fontweight="bold", va="top", color="#1b3a6b")
    y = 0.80
    for line in pa.insights(df):
        ax.text(0.01, y, "•  " + textwrap.fill(line, 150), fontsize=11, va="top")
        y -= 0.16
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path, dpi=110)
    plt.close(fig)
    return path


def build_html(df, path=None):
    """Simple static HTML page that shows the KPIs, charts and insights (open in any browser)."""
    path = path or os.path.join(ROOT, "outputs", "dashboard.html")
    s = pa.summary(df)
    kpis = [("Total students", s["total_students"]), ("Average marks", s["average_marks"]),
            ("Highest scorer", f"{s['highest_scorer']} ({s['highest_average']})"),
            ("Average attendance", f"{s['average_attendance']}%"), ("Pass rate", f"{s['pass_percentage']}%"),
            ("Need support", s["needs_support"])]
    cards = "".join(f"<div class='card'><b>{v}</b><span>{k}</span></div>" for k, v in kpis)
    charts = "".join(f"<img src='charts/{n}' alt='{n}'>" for n in sorted(os.listdir(CHART_DIR)) if n.endswith(".png"))
    insights = "".join(f"<li>{i}</li>" for i in pa.insights(df))
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Academic Performance Dashboard</title>
<style>body{{font-family:system-ui,sans-serif;background:#f4f6fa;margin:0;padding:24px;color:#222}}
h1{{color:#1b3a6b}}.kpis{{display:flex;flex-wrap:wrap;gap:12px}}.card{{background:#fff;border:1px solid #c9d1e0;border-radius:8px;
padding:14px 18px;min-width:150px}}.card b{{display:block;font-size:20px;color:#1b3a6b}}.card span{{color:#666;font-size:13px}}
.charts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(380px,1fr));gap:14px;margin-top:20px}}
img{{width:100%;background:#fff;border:1px solid #dde3ee;border-radius:8px}}li{{margin:6px 0}}</style></head>
<body><h1>Academic Performance Dashboard</h1><div class="kpis">{cards}</div><h2>Insights</h2><ul>{insights}</ul>
<h2>Charts</h2><div class="charts">{charts}</div></body></html>"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path
