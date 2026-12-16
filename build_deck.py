"""Build the management deck from the task's CSV files. All figures are computed here."""
from pathlib import Path

import pandas as pd
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.util import Inches, Pt

ROOT = Path(__file__).parent
DATA = ROOT / "Candidate task 1 - Data to report" / "Candidate task 1" / "Sample files"
OUT = ROOT / "output" / "ai_usage_review.pptx"
NAVY, TEAL, GREY = RGBColor(7, 35, 66), RGBColor(0, 150, 136), RGBColor(170, 184, 194)
ORANGE, WHITE = RGBColor(230, 126, 34), RGBColor(255, 255, 255)


def load():
    """Usage events joined with the team of each user."""
    usage = pd.read_csv(DATA / "usage-events.csv")
    lic = pd.read_csv(DATA / "license-assignments.csv")
    return usage.merge(lic, on="user_id", how="left", validate="m:1"), lic


def text(slide, x, y, w, h, lines, size=16, color=NAVY, bold=False):
    """Add a text box with one paragraph per line."""
    tf = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text, p.space_after = line, Pt(8)
        p.font.size, p.font.bold, p.font.color.rgb = Pt(size), bold, color


def new_slide(prs, title):
    """Blank slide with a headline bar that states the message."""
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bar = s.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(1.15))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()
    text(s, 0.5, 0.28, 12.3, 0.7, [title], 24, WHITE, True)
    return s


def chart(slide, x, y, w, h, cats, series, colors, kind=XL_CHART_TYPE.COLUMN_STACKED, labels=False):
    """Native, editable PowerPoint chart."""
    data = CategoryChartData()
    data.categories = cats
    for name, vals in series:
        data.add_series(name, [round(float(v)) for v in vals])
    c = slide.shapes.add_chart(kind, Inches(x), Inches(y), Inches(w), Inches(h), data).chart
    c.font.size = Pt(11)
    c.has_legend = len(series) > 1
    if c.has_legend:
        c.legend.position, c.legend.include_in_layout = XL_LEGEND_POSITION.BOTTOM, False
    c.value_axis.has_major_gridlines = False
    c.value_axis.tick_labels.number_format = "#,##0"
    c.value_axis.tick_labels.number_format_is_linked = False
    for s, col in zip(c.plots[0].series, colors):
        s.format.fill.solid()
        s.format.fill.fore_color.rgb = col
    if labels:
        c.plots[0].has_data_labels = True
        c.plots[0].data_labels.number_format = "#,##0"
        c.plots[0].data_labels.number_format_is_linked = False


def table(slide, x, y, w, rows, widths, size=13):
    """Simple table; first row is the header."""
    t = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w),
                               Inches(0.4 * len(rows))).table
    for j, width in enumerate(widths):
        t.columns[j].width = Inches(width)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = t.cell(i, j)
            cell.text = str(val)
            cell.text_frame.paragraphs[0].font.size = Pt(size)
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY if i == 0 else WHITE
            cell.text_frame.paragraphs[0].font.color.rgb = WHITE if i == 0 else NAVY


def build():
    """Compute the findings and write the seven slides."""
    d, lic = load()
    week = d.week_start_utc
    weeks = sorted(week.unique())
    names = [f"{pd.Timestamp(w).day} {pd.Timestamp(w):%b}" for w in weeks]
    total = d.groupby(week).credits.sum()
    w27 = d[d.workflow_id == "WF-027"].groupby("week_start_utc").agg(
        credits=("credits", "sum"), runs=("execution_id", "nunique"),
        users=("user_id", "nunique")).reindex(weeks)
    w118 = d[d.workflow_id == "WF-118"].groupby("week_start_utc").agg(
        credits=("credits", "sum"), runs=("execution_id", "nunique"),
        users=("user_id", "nunique")).reindex(weeks).fillna(0)
    spike, normal27 = "2026-09-14", w27.credits.drop("2026-09-14").mean()
    before, after = w118.credits["2026-08-31"], w118.credits["2026-09-07"]
    rest = total - w27.credits - w118.credits
    first, last = weeks[0], weeks[-1]
    growth = total[last] - total[first]
    growth118 = w118.credits[last] - w118.credits[first]

    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)

    s = new_slide(prs, "Two workflows explain most of what changed in AI usage")
    text(s, 0.6, 1.5, 12, 0.4, ["6 July to 27 September 2026 · 12 complete weeks · credits = usage units in the data"], 14)
    for i, (big, small) in enumerate([
        (f"{d.credits.sum() / 1e6:.2f}M", "credits used in 12 weeks"),
        (f"{total[spike] / 1000:.0f}k", "peak week (14 Sept)"),
        (f"{d.user_id.nunique():,} / {len(lic):,}", "licensed users who were active"),
    ]):
        text(s, 0.6 + i * 4.1, 2.1, 3.9, 0.8, [big], 40, TEAL, True)
        text(s, 0.6 + i * 4.1, 3.0, 3.9, 0.5, [small], 14)
    text(s, 0.6, 4.1, 12, 3, [
        f"1. The September peak is one scheduled workflow (WF-027, Service Operations): "
        f"{w27.credits[spike]:,.0f} credits against about {normal27:,.0f} in other weeks.",
        f"2. A lasting increase: WF-118 (Knowledge Enablement) went from {before:,.0f} to {after:,.0f} "
        f"credits a week after a model change.",
        f"3. Weekly usage rose by {growth:,.0f} credits from the first to the last week; "
        f"{growth118 / growth:.0%} of that is WF-118.",
        "Ask: confirm both changes were intended, and name an owner for each.",
    ], 18)

    s = new_slide(prs, "Without these two workflows, weekly usage is broadly stable")
    chart(s, 0.6, 1.4, 12.1, 5.4, names, [
        ("All other usage", rest), ("WF-118", w118.credits), ("WF-027", w27.credits)],
        [GREY, TEAL, ORANGE])
    text(s, 0.6, 6.85, 12, 0.4, [
        f"All other usage: {rest[first]:,.0f} credits in week 1, {rest[last]:,.0f} in week 12 "
        f"({rest[last] / rest[first] - 1:+.0%}). Weeks start Monday (UTC)."], 13)

    s = new_slide(prs, f"The peak: WF-027 ran {w27.runs[spike]:.0f} times in one week instead of "
                       f"{w27.runs[first]:.0f}")
    chart(s, 0.6, 1.4, 8.2, 5.4, names, [("WF-027 runs per week", w27.runs)], [ORANGE], labels=True)
    text(s, 9.2, 1.6, 3.6, 5, [
        "What the data shows",
        "Normally weekdays at 09:00 UTC.",
        "In the week of 14 Sept: every 15 minutes, day and night, all 7 days.",
        f"{w27.credits[spike] / w27.runs[spike]:,.0f} credits per run, in line with other weeks.",
        f"{w27.users.max():.0f} account. Back to normal the following week.",
        "Not known from the data: why the schedule changed and whether it was intended.",
    ], 16)

    s = new_slide(prs, "The lasting increase: WF-118 moved to a costlier model")
    chart(s, 0.6, 1.4, 8.2, 5.4, names, [("WF-118 credits per week", w118.credits)], [TEAL], labels=True)
    text(s, 9.2, 1.6, 3.6, 5, [
        "What the data shows",
        "Started the week of 27 July.",
        "From 7 Sept: model 6 Astra instead of 6 Terra.",
        f"Same {w118.runs[last]:.0f} runs, {w118.users[last]:.0f} accounts and token volume each week.",
        f"Credits {after / before:.1f}x higher: +{after - before:,.0f} a week, about "
        f"{(after - before) * 52 / 1e6:.2f}M a year if nothing changes.",
        "Not known from the data: whether the results are better.",
    ], 16)

    s = new_slide(prs, "By team: two teams stand out, the others move little")
    team = d.pivot_table(index="team", columns="week_start_utc", values="credits", aggfunc="sum")
    base, recent = team[weeks[:4]].mean(axis=1), team[weeks[-4:]].mean(axis=1)
    licensed, active = lic.team.value_counts(), d.groupby("team").user_id.nunique()
    rows = [["Team", "Credits (12 weeks)", "Share", "Avg week: first 4", "Avg week: last 4",
             "Change", "Licences", "Active user IDs", "Without use"]]
    for t, v in team.sum(axis=1).sort_values(ascending=False).items():
        rows.append([t, f"{v:,.0f}", f"{v / d.credits.sum():.0%}", f"{base[t]:,.0f}",
                     f"{recent[t]:,.0f}", f"{recent[t] / base[t] - 1:+.0%}",
                     f"{licensed[t]}", f"{active[t]}", f"{licensed[t] - active[t]}"])
    rows.append(["All teams", f"{d.credits.sum():,.0f}", "100%", f"{base.sum():,.0f}", f"{recent.sum():,.0f}",
                 f"{recent.sum() / base.sum() - 1:+.0%}", f"{len(lic):,}", f"{d.user_id.nunique():,}",
                 f"{len(lic) - d.user_id.nunique()}"])
    table(s, 0.6, 1.5, 12.1, rows, [2.6, 1.6, 0.8, 1.45, 1.45, 0.95, 1.05, 1.15, 1.05], 12)
    text(s, 0.6, 6.5, 12, 0.8, [
        "The last 4 weeks include the one-off WF-027 peak, which raises the Service Operations figure."], 13)

    s = new_slide(prs, "Who should follow up, and what to ask")
    table(s, 0.6, 1.6, 12.1, [
        ["Priority", "Who", "Question", "Check next week"],
        ["1. WF-118", "Knowledge Enablement lead", "Is 6 Astra needed, or does 6 Terra do the job?",
         "Credits per run"],
        ["2. WF-027", "Service Operations lead", "Why every 15 minutes? What stops it happening again?",
         "Runs per week"],
        ["3. Monitoring", "AI workspace lead", "Alert when a workflow's runs or cost per run jump?",
         "Alerts raised"],
        ["4. Licences", "All team leads", f"Are the {len(lic) - d.user_id.nunique()} unused licences still needed?",
         "Active users"],
    ], [1.8, 2.7, 5.4, 2.2], 15)
    text(s, 0.6, 4.4, 12, 2, [
        "Limits of this review",
        "The data has no workflow owners, no business value or output quality, and no price per credit.",
        "Roles under 'Who' are suggested from the team of the accounts involved.",
    ], 15)

    s = new_slide(prs, "Existing usage: mostly everyday work, and steady")
    base_use = d[~d.workflow_id.isin(["WF-027", "WF-118"])]
    used = base_use.credits.sum()
    text(s, 0.6, 1.4, 12, 0.4, [
        f"All usage except WF-027 and WF-118: {used:,.0f} credits, {used / d.credits.sum():.0%} of the total. "
        f"{base_use.workflow_id.isna().sum() / len(base_use):.0%} of these requests have no workflow."], 16)
    for i, (head, col) in enumerate([("Product", "product"), ("Model", "model"), ("Where used", "client_surface")]):
        g = base_use.groupby(col).credits.sum().sort_values(ascending=False)
        table(s, 0.6 + i * 4.15, 2.2, 3.8, [[head, "Share"]] + [[k, f"{v / used:.0%}"] for k, v in g.items()],
              [2.8, 1.0])
    text(s, 0.6, 6.4, 12, 0.8, [
        "Includes 8 small scheduled workflows (WF-013 to WF-020). Shares are of credits over 12 weeks."], 13)

    OUT.parent.mkdir(exist_ok=True)
    prs.save(OUT)
    print(f"total={d.credits.sum():,.2f} rows={len(d)} spike={total[spike]:,.0f} "
          f"growth={growth:,.0f} wf118_share={growth118 / growth:.0%} rest={rest[first]:,.0f}->{rest[last]:,.0f}")


if __name__ == "__main__":
    build()
