"""Generate gap analysis figures for the systematic review."""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR = BASE_DIR / "output" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

COLORS = {
    "primary": "#1e3a5f",
    "secondary": "#0d7377",
    "accent1": "#e8630a",
    "accent2": "#f4a259",
    "accent3": "#bc4749",
    "text": "#2d3436",
    "grid": "#ecf0f1",
    "critical": "#c0392b",
    "severe": "#e74c3c",
}


def get_layout():
    return dict(
        font=dict(family="Inter, Helvetica Neue, sans-serif", color=COLORS["text"]),
        paper_bgcolor="white",
        plot_bgcolor="white",
    )


def create_gap_summary_figure():
    """Create horizontal bar chart showing critical evidence gaps."""
    gap_summary = [
        {"Domain": "Clinical Utility Unknown", "Gap_Pct": 95.2, "Color": COLORS["critical"]},
        {"Domain": "External Validation Missing", "Gap_Pct": 94.2, "Color": COLORS["critical"]},
        {"Domain": "Equity Assessment Absent", "Gap_Pct": 100.0, "Color": COLORS["critical"]},
        {"Domain": "Specialism Fragmentation", "Gap_Pct": 58.0, "Color": COLORS["severe"]},
        {"Domain": "Reporting Standards", "Gap_Pct": 76.2, "Color": COLORS["severe"]},
        {"Domain": "Multimodal PGHD", "Gap_Pct": 100.0, "Color": COLORS["critical"]},
        {"Domain": "Clinical Deployment", "Gap_Pct": 100.0, "Color": COLORS["critical"]},
        {"Domain": "Prospective Validation", "Gap_Pct": 92.3, "Color": COLORS["critical"]},
    ]
    gap_df = pd.DataFrame(gap_summary).sort_values("Gap_Pct", ascending=True)

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=gap_df["Gap_Pct"], y=gap_df["Domain"], orientation="h",
        marker=dict(color=gap_df["Color"], line=dict(color="white", width=1.5)),
        text=[f"{pct:.0f}%" for pct in gap_df["Gap_Pct"]], textposition="outside",
    ))
    fig.update_layout(
        **get_layout(),
        title=dict(text="<b>Critical Evidence Gaps (N=21)</b>", x=0.5),
        xaxis=dict(title="Evidence Gap (%)", range=[0, 115], showgrid=True, gridcolor=COLORS["grid"]),
        yaxis=dict(title=""),
        height=450, width=750, margin=dict(l=180, r=60, t=60, b=50),
    )
    return fig


def create_trl_funnel_figure():
    """Create stacked bar showing translational readiness levels."""
    fig = go.Figure()
    stages = [
        ("TRL 4-5: Feasibility", 39, COLORS["secondary"]),
        ("TRL 6: External Validation", 3, COLORS["accent2"]),
        ("TRL 7: Prospective", 4, COLORS["accent1"]),
        ("TRL 8-9: Deployment", 0, COLORS["accent3"]),
    ]
    for name, count, color in stages:
        fig.add_trace(go.Bar(
            y=["Evaluations (N=52)"], x=[max(count, 1)], name=name, orientation="h",
            marker=dict(color=color, line=dict(color="white", width=1)),
            text=[f"n={count}"], textposition="inside", textfont=dict(color="white"),
        ))
    fig.update_layout(
        **get_layout(),
        title=dict(text="<b>Translational Readiness Assessment</b>", x=0.5),
        barmode="stack",
        xaxis=dict(title="Number of Evaluations", showgrid=True, gridcolor=COLORS["grid"]),
        legend=dict(orientation="h", y=-0.3, x=0.5, xanchor="center"),
        height=300, width=750, margin=dict(l=150, r=40, t=60, b=100),
    )
    return fig


def create_combined_figure():
    """Create combined figure with gaps and TRL assessment."""
    fig = make_subplots(rows=2, cols=1, row_heights=[0.65, 0.35], vertical_spacing=0.15,
                        subplot_titles=("<b>Critical Evidence Gaps (N=21)</b>", "<b>Translational Readiness</b>"))

    gap_summary = [
        {"Domain": "Clinical Utility Unknown", "Gap_Pct": 95.2, "Color": COLORS["critical"]},
        {"Domain": "External Validation Missing", "Gap_Pct": 94.2, "Color": COLORS["critical"]},
        {"Domain": "Equity Assessment Absent", "Gap_Pct": 100.0, "Color": COLORS["critical"]},
        {"Domain": "Specialism Fragmentation", "Gap_Pct": 58.0, "Color": COLORS["severe"]},
        {"Domain": "Reporting Standards", "Gap_Pct": 76.2, "Color": COLORS["severe"]},
        {"Domain": "Multimodal PGHD", "Gap_Pct": 100.0, "Color": COLORS["critical"]},
        {"Domain": "Clinical Deployment", "Gap_Pct": 100.0, "Color": COLORS["critical"]},
        {"Domain": "Prospective Validation", "Gap_Pct": 92.3, "Color": COLORS["critical"]},
    ]
    gap_df = pd.DataFrame(gap_summary).sort_values("Gap_Pct", ascending=True)

    fig.add_trace(go.Bar(
        x=gap_df["Gap_Pct"], y=gap_df["Domain"], orientation="h",
        marker=dict(color=gap_df["Color"], line=dict(color="white", width=1.5)),
        text=[f"{pct:.0f}%" for pct in gap_df["Gap_Pct"]], textposition="outside", showlegend=False,
    ), row=1, col=1)

    trl_data = [
        ("Feasibility (TRL 4-5)", 39, COLORS["secondary"]),
        ("External Val (TRL 6)", 3, COLORS["accent2"]),
        ("Prospective (TRL 7)", 4, COLORS["accent1"]),
        ("Deployment (TRL 8-9)", 0, COLORS["accent3"]),
    ]
    for name, count, color in trl_data:
        fig.add_trace(go.Bar(
            y=["Evaluations (N=52)"], x=[max(count, 1)], name=name, orientation="h",
            marker=dict(color=color, line=dict(color="white", width=1)),
            text=[f"n={count}"], textposition="inside", textfont=dict(color="white"),
        ), row=2, col=1)

    fig.update_layout(
        **get_layout(), barmode="stack", height=650, width=800,
        margin=dict(l=200, r=60, t=40, b=60),
        legend=dict(orientation="h", y=-0.12, x=0.5, xanchor="center"),
    )
    fig.update_xaxes(title_text="Evidence Gap (%)", range=[0, 115], showgrid=True, gridcolor=COLORS["grid"], row=1, col=1)
    fig.update_xaxes(title_text="Number of Evaluations", showgrid=True, gridcolor=COLORS["grid"], row=2, col=1)
    return fig


def main():
    print("Creating gap analysis figures...")

    fig1 = create_gap_summary_figure()
    fig1.write_image(OUTPUT_DIR / "fig_evidence_gaps.png", scale=3)
    fig1.write_image(OUTPUT_DIR / "fig_evidence_gaps.pdf")
    fig1.write_html(OUTPUT_DIR / "fig_evidence_gaps.html")

    fig2 = create_trl_funnel_figure()
    fig2.write_image(OUTPUT_DIR / "fig_translational_readiness.png", scale=3)
    fig2.write_image(OUTPUT_DIR / "fig_translational_readiness.pdf")
    fig2.write_html(OUTPUT_DIR / "fig_translational_readiness.html")

    fig3 = create_combined_figure()
    fig3.write_image(OUTPUT_DIR / "fig_gap_analysis_combined.png", scale=3)
    fig3.write_image(OUTPUT_DIR / "fig_gap_analysis_combined.pdf")
    fig3.write_html(OUTPUT_DIR / "fig_gap_analysis_combined.html")

    print(f"Done. Output in {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
