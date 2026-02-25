"""Analyze performance metrics and evaluation approaches."""

import pandas as pd
import numpy as np
from pathlib import Path
from _utils import count_multi_value_column, save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    df_studies = pd.read_excel(DATA_DIR / "extracted_studies.xlsx")
    df_evals = pd.read_excel(DATA_DIR / "extracted_study_evaluations.xlsx")
    n_studies = len(df_studies)
    n_evals = len(df_evals)
    print(f"Loaded {n_studies} studies, {n_evals} evaluations")

    # Performance metrics used
    metric_counts = count_multi_value_column(df_studies["Performance Metrics"])
    metric_df = pd.DataFrame(metric_counts.most_common(), columns=["Metric", "Count"])
    metric_df["Percentage"] = (metric_df["Count"] / n_studies * 100).round(1)
    save_csv(metric_df, OUTPUT_DIR / "performance_metrics_distribution.csv")

    # Major performance metrics
    major_df = df_evals["Major performance metric"].value_counts().reset_index()
    major_df.columns = ["Major_Metric", "Count"]
    major_df["Percentage"] = (major_df["Count"] / n_evals * 100).round(1)
    save_csv(major_df, OUTPUT_DIR / "major_performance_metrics.csv")

    # Best algorithm performance statistics
    best_perf = pd.to_numeric(df_evals["Best algorithm performance"], errors="coerce").dropna()
    perf_stats = {
        "n_valid": len(best_perf),
        "min": best_perf.min(),
        "max": best_perf.max(),
        "mean": best_perf.mean(),
        "median": best_perf.median(),
    }

    # Performance ranges
    if len(best_perf) > 0:
        bins = [0, 0.6, 0.7, 0.8, 0.9, 1.0]
        labels = ["<0.60", "0.60-0.69", "0.70-0.79", "0.80-0.89", "0.90-1.00"]
        perf_binned = pd.cut(best_perf, bins=bins, labels=labels, include_lowest=True)
        range_df = perf_binned.value_counts().reset_index()
        range_df.columns = ["Range", "Count"]
        save_csv(range_df, OUTPUT_DIR / "performance_ranges.csv")

    # Task types
    task_df = df_evals["Task type"].value_counts().reset_index()
    task_df.columns = ["Task_Type", "Count"]
    save_csv(task_df, OUTPUT_DIR / "task_type_distribution.csv")

    # Study design / validation approach
    design_counts = count_multi_value_column(df_evals["Study design"])
    design_df = pd.DataFrame(design_counts.most_common(), columns=["Study_Design", "Count"])
    design_df["Percentage"] = (design_df["Count"] / n_evals * 100).round(1)
    save_csv(design_df, OUTPUT_DIR / "study_design_distribution.csv")

    # Validation summary
    internal_count = sum(c for d, c in design_counts.items() if "internal" in d.lower())
    external_count = sum(c for d, c in design_counts.items() if "external" in d.lower())
    retrospective_count = sum(c for d, c in design_counts.items() if "retrospective" in d.lower())
    prospective_count = sum(c for d, c in design_counts.items() if "prospective" in d.lower())

    # Dataset sizes
    dataset_sizes = pd.to_numeric(df_evals["Dataset size (samples)"], errors="coerce").dropna()
    size_categories = {
        "Small (<500)": (dataset_sizes < 500).sum(),
        "Medium (500-5000)": ((dataset_sizes >= 500) & (dataset_sizes < 5000)).sum(),
        "Large (5000-50000)": ((dataset_sizes >= 5000) & (dataset_sizes < 50000)).sum(),
        "Very Large (≥50000)": (dataset_sizes >= 50000).sum(),
    }
    size_df = pd.DataFrame([(k, v) for k, v in size_categories.items()], columns=["Category", "Count"])
    save_csv(size_df, OUTPUT_DIR / "dataset_size_categories.csv")

    # Performance by metric type
    df_evals["Best_perf_numeric"] = pd.to_numeric(df_evals["Best algorithm performance"], errors="coerce")
    metric_performance = []
    for metric in df_evals["Major performance metric"].unique():
        metric_data = df_evals[df_evals["Major performance metric"] == metric]["Best_perf_numeric"].dropna()
        if len(metric_data) > 0:
            metric_performance.append({
                "Metric": metric,
                "N_evaluations": len(metric_data),
                "Min": metric_data.min(),
                "Max": metric_data.max(),
                "Mean": metric_data.mean(),
                "Median": metric_data.median(),
            })
    metric_perf_df = pd.DataFrame(metric_performance).sort_values("N_evaluations", ascending=False)
    save_csv(metric_perf_df, OUTPUT_DIR / "performance_by_metric_type.csv")

    # Validation summary by study
    internal_studies = df_evals[df_evals["Study design"].str.contains("Internal|internal", na=False)]["Evaluation ID"].str.extract(r"(S\d+)")[0].nunique()
    external_studies = df_evals[df_evals["Study design"].str.contains("External|external", na=False)]["Evaluation ID"].str.extract(r"(S\d+)")[0].nunique()
    retrospective_studies = df_evals[df_evals["Study design"].str.contains("Retrospective|retrospective", na=False)]["Evaluation ID"].str.extract(r"(S\d+)")[0].nunique()
    prospective_studies = df_evals[df_evals["Study design"].str.contains("Prospective|prospective", na=False)]["Evaluation ID"].str.extract(r"(S\d+)")[0].nunique()

    # Summary
    summary = {
        "Total_studies": n_studies,
        "Total_evaluations": n_evals,
        "Performance_min": best_perf.min() if len(best_perf) > 0 else None,
        "Performance_max": best_perf.max() if len(best_perf) > 0 else None,
        "Performance_mean": best_perf.mean() if len(best_perf) > 0 else None,
        "Internal_validation_studies": internal_studies,
        "External_validation_studies": external_studies,
        "Retrospective_studies": retrospective_studies,
        "Prospective_studies": prospective_studies,
    }
    save_csv(pd.DataFrame([summary]), OUTPUT_DIR / "performance_summary.csv")
    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()
