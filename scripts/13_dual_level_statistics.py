"""Compare study-level vs evaluation-level statistics to assess weighting bias."""

import pandas as pd
from pathlib import Path
from _utils import save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    df_studies = pd.read_excel(DATA_DIR / "extracted_studies.xlsx")
    df_evals = pd.read_excel(DATA_DIR / "extracted_study_evaluations.xlsx")
    n_studies = len(df_studies)
    n_evals = len(df_evals)

    # Extract study ID from evaluation ID
    df_evals["Study_ID"] = df_evals["Evaluation ID"].str.extract(r"(S\d+)")[0]

    # Validation approach - evaluation level
    eval_internal = df_evals["Study design"].str.contains("Internal|internal", na=False).sum()
    eval_external = df_evals["Study design"].str.contains("External|external", na=False).sum()
    eval_prospective = df_evals["Study design"].str.contains("Prospective|prospective", na=False).sum()
    eval_retrospective = df_evals["Study design"].str.contains("Retrospective|retrospective", na=False).sum()

    # Validation approach - study level (any study with at least one such evaluation)
    study_internal = df_evals[df_evals["Study design"].str.contains("Internal|internal", na=False)]["Study_ID"].nunique()
    study_external = df_evals[df_evals["Study design"].str.contains("External|external", na=False)]["Study_ID"].nunique()
    study_prospective = df_evals[df_evals["Study design"].str.contains("Prospective|prospective", na=False)]["Study_ID"].nunique()
    study_retrospective = df_evals[df_evals["Study design"].str.contains("Retrospective|retrospective", na=False)]["Study_ID"].nunique()

    comparison = pd.DataFrame({
        "Validation_Type": ["Internal", "External", "Prospective", "Retrospective"],
        "Eval_Count": [eval_internal, eval_external, eval_prospective, eval_retrospective],
        "Eval_Pct": [round(x / n_evals * 100, 1) for x in [eval_internal, eval_external, eval_prospective, eval_retrospective]],
        "Study_Count": [study_internal, study_external, study_prospective, study_retrospective],
        "Study_Pct": [round(x / n_studies * 100, 1) for x in [study_internal, study_external, study_prospective, study_retrospective]],
    })
    save_csv(comparison, OUTPUT_DIR / "study_vs_eval_validation.csv")

    # Evaluations per study distribution
    evals_per_study = df_evals.groupby("Study_ID").size()
    dist_df = evals_per_study.value_counts().reset_index()
    dist_df.columns = ["N_Evaluations", "N_Studies"]
    dist_df = dist_df.sort_values("N_Evaluations")
    save_csv(dist_df, OUTPUT_DIR / "evaluations_per_study.csv")

    # Summary
    summary = pd.DataFrame([{
        "Total_studies": n_studies,
        "Total_evaluations": n_evals,
        "Avg_evals_per_study": round(n_evals / n_studies, 2),
        "Internal_eval_pct": round(eval_internal / n_evals * 100, 1),
        "Internal_study_pct": round(study_internal / n_studies * 100, 1),
        "External_eval_pct": round(eval_external / n_evals * 100, 1),
        "External_study_pct": round(study_external / n_studies * 100, 1),
    }])
    save_csv(summary, OUTPUT_DIR / "dual_level_summary.csv")
    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()