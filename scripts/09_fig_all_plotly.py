"""Generate figures for the systematic review using Plotly."""

import pandas as pd
from pathlib import Path
import plotly.graph_objects as go
from matplotlib.colors import LinearSegmentedColormap, to_hex
import warnings

warnings.filterwarnings("ignore")

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR = BASE_DIR / "output" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

COLORS = {
    "primary": "#1e3a5f",
    "secondary": "#0d7377",
    "tertiary": "#14a3a8",
    "accent1": "#e8630a",
    "accent2": "#f4a259",
    "accent3": "#bc4749",
    "low": "#e76f51",
    "medium": "#e9c46a",
    "high": "#2a9d8f",
    "text": "#2d3436",
    "grid": "#ecf0f1",
}


def get_gradient_colors(n, start="#b2dfdb", end="#00695c"):
    """Generate n colors as a gradient."""
    cmap = LinearSegmentedColormap.from_list("custom", [start, end], N=n)
    return [to_hex(cmap(i / (n - 1))) for i in range(n)]


def get_layout():
    """Return consistent layout settings."""
    return dict(
        font=dict(family="Inter, Helvetica Neue, Arial, sans-serif", size=12, color=COLORS["text"]),
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin=dict(l=10, r=40, t=50, b=50),
        xaxis=dict(showgrid=True, gridcolor=COLORS["grid"], showline=True, linecolor=COLORS["text"]),
        yaxis=dict(showgrid=False, showline=False, automargin=True),
    )


def save_figure(fig, name, width=800, height=500):
    """Save figure in PNG, PDF, and HTML formats."""
    fig.write_image(OUTPUT_DIR / f"{name}.png", scale=3, width=width, height=height)
    fig.write_image(OUTPUT_DIR / f"{name}.pdf", width=width, height=height)
    fig.write_html(OUTPUT_DIR / f"{name}.html", include_plotlyjs="cdn")


def create_year_distribution():
    df = pd.read_csv(DATA_DIR / "year_distribution.csv")
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df["Year"].astype(str), y=df["Count"],
        marker=dict(color=COLORS["primary"], line=dict(color="white", width=1.5)),
        text=df["Count"], textposition="outside",
    ))
    fig.update_layout(**get_layout(), title=dict(text="<b>Publication Year Distribution</b>", x=0.5),
                      xaxis_title="Publication Year", yaxis_title="Number of Studies", bargap=0.3)
    save_figure(fig, "fig_year_distribution", 600, 400)


def create_country_distribution():
    df = pd.read_csv(DATA_DIR / "country_distribution.csv")
    df = df[df["Country"] != "NR"].sort_values("Count", ascending=True)
    colors = [COLORS["accent1"] if c == "United States" else COLORS["secondary"] for c in df["Country"]]
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df["Country"], x=df["Count"], orientation="h",
        marker=dict(color=colors, line=dict(color="white", width=1.5)),
        text=[f"n={c}" for c in df["Count"]], textposition="outside",
    ))
    fig.update_layout(**get_layout(), title=dict(text="<b>Geographic Distribution</b>", x=0.5),
                      xaxis_title="Number of Studies", bargap=0.25)
    save_figure(fig, "fig_country_distribution", 650, 450)


def create_pghd_modalities():
    df = pd.read_csv(DATA_DIR / "pghd_summary.csv").sort_values("Study_Count", ascending=True)
    colors = get_gradient_colors(len(df))
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df["PGHD_Category"], x=df["Study_Count"], orientation="h",
        marker=dict(color=colors, line=dict(color="white", width=1.5)),
        text=[f'n={c} ({p:.0f}%)' for c, p in zip(df["Study_Count"], df["Percentage"])], textposition="outside",
    ))
    fig.update_layout(**get_layout(), title=dict(text="<b>Patient-Generated Health Data Modalities</b>", x=0.5),
                      xaxis_title="Number of Studies", bargap=0.3)
    save_figure(fig, "fig_pghd_modalities", 750, 350)


def create_ai_paradigms():
    df = pd.read_csv(DATA_DIR / "ai_paradigm_distribution.csv").sort_values("Count", ascending=True)
    palette = [COLORS["primary"], COLORS["secondary"], COLORS["accent1"], COLORS["accent2"], COLORS["tertiary"]]
    colors = palette[:len(df)][::-1]
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df["AI_Paradigm"], x=df["Count"], orientation="h",
        marker=dict(color=colors, line=dict(color="white", width=1.5)),
        text=[f'n={c} ({p:.0f}%)' for c, p in zip(df["Count"], df["Percentage"])], textposition="outside",
    ))
    fig.update_layout(**get_layout(), title=dict(text="<b>AI/ML Paradigm Distribution</b>", x=0.5),
                      xaxis_title="Number of Studies", bargap=0.3)
    save_figure(fig, "fig_ai_paradigms", 650, 350)


def create_top_algorithms():
    df = pd.read_csv(DATA_DIR / "algorithm_distribution.csv").head(10).sort_values("Count", ascending=True)

    def get_algo_color(algo):
        algo_lower = algo.lower()
        if any(x in algo_lower for x in ["neural", "cnn", "lstm", "bert", "transformer", "deep"]):
            return COLORS["accent1"]
        elif any(x in algo_lower for x in ["forest", "boost", "xgb", "lgbm", "gradient"]):
            return COLORS["secondary"]
        return COLORS["primary"]

    colors = [get_algo_color(a) for a in df["Algorithm"]]
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df["Algorithm"], x=df["Count"], orientation="h",
        marker=dict(color=colors, line=dict(color="white", width=1.5)),
        text=[f'n={c} ({p:.0f}%)' for c, p in zip(df["Count"], df["Percentage"])], textposition="outside", showlegend=False,
    ))
    for color, name in [(COLORS["primary"], "Traditional ML"), (COLORS["secondary"], "Ensemble"), (COLORS["accent1"], "Deep Learning")]:
        fig.add_trace(go.Bar(x=[None], y=[None], marker=dict(color=color), name=name, showlegend=True))
    fig.update_layout(**get_layout(), title=dict(text="<b>Most Frequently Used Algorithms (Top 10)</b>", x=0.5),
                      xaxis_title="Number of Studies", bargap=0.25,
                      legend=dict(orientation="h", y=-0.2, x=0.5, xanchor="center"))
    save_figure(fig, "fig_top_algorithms", 750, 500)


def create_precare_processes():
    df = pd.read_csv(DATA_DIR / "purpose_of_intervention.csv").sort_values("Count", ascending=True)
    colors = get_gradient_colors(len(df))
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df["Purpose"], x=df["Count"], orientation="h",
        marker=dict(color=colors, line=dict(color="white", width=1.5)),
        text=[f'n={c} ({p:.0f}%)' for c, p in zip(df["Count"], df["Percentage"])], textposition="outside",
    ))
    fig.update_layout(**get_layout(), title=dict(text="<b>Pre-Care Process Applications</b>", x=0.5),
                      xaxis_title="Number of Studies", bargap=0.2)
    save_figure(fig, "fig_precare_processes", 850, 550)


def create_outcomes_reporting():
    df = pd.read_csv(DATA_DIR / "outcomes_reporting_summary.csv")
    df["Pct"] = pd.to_numeric(df["Percentage"], errors="coerce")
    df = df.sort_values("Studies_Reporting", ascending=True)
    colors = [COLORS["low"] if p < 15 else (COLORS["medium"] if p < 30 else COLORS["high"]) for p in df["Pct"]]
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df["Outcome_Type"], x=df["Studies_Reporting"], orientation="h",
        marker=dict(color=colors, line=dict(color="white", width=1.5)),
        text=[f'n={c} ({p:.0f}%)' for c, p in zip(df["Studies_Reporting"], df["Pct"])], textposition="outside", showlegend=False,
    ))
    for color, name in [(COLORS["low"], "<15% reported"), (COLORS["medium"], "15-30% reported"), (COLORS["high"], ">30% reported")]:
        fig.add_trace(go.Bar(x=[None], y=[None], marker=dict(color=color), name=name, showlegend=True))
    fig.update_layout(**get_layout(), title=dict(text="<b>Outcomes Reporting by Type</b>", x=0.5),
                      xaxis_title="Number of Studies", bargap=0.25,
                      legend=dict(orientation="h", y=-0.25, x=0.5, xanchor="center"))
    save_figure(fig, "fig_outcomes_reporting", 750, 450)


def create_learning_setup():
    df = pd.read_csv(DATA_DIR / "learning_setup_distribution.csv").sort_values("Count", ascending=True)
    colors = get_gradient_colors(len(df))
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df["Learning_Setup"], x=df["Count"], orientation="h",
        marker=dict(color=colors, line=dict(color="white", width=1.5)),
        text=[f'n={c} ({p:.0f}%)' for c, p in zip(df["Count"], df["Percentage"])], textposition="outside",
    ))
    fig.update_layout(**get_layout(), title=dict(text="<b>Learning Setup Distribution</b>", x=0.5),
                      xaxis_title="Number of Studies", bargap=0.35)
    save_figure(fig, "fig_learning_setup", 550, 280)


def main():
    print("Creating figures...")
    create_year_distribution()
    create_country_distribution()
    create_pghd_modalities()
    create_ai_paradigms()
    create_top_algorithms()
    create_precare_processes()
    create_outcomes_reporting()
    create_learning_setup()
    print(f"Done. Output in {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
