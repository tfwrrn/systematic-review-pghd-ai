"""Extract and compare characteristics of the three LLM studies."""

import pandas as pd
from pathlib import Path
from _utils import save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LLM_STUDY_IDS = ["S05", "S12", "S21"]


def main():
    df_studies = pd.read_excel(DATA_DIR / "extracted_studies.xlsx")
    df_evals = pd.read_excel(DATA_DIR / "extracted_study_evaluations.xlsx")

    # Filter to LLM studies
    llm_studies = df_studies[df_studies["Study ID"].isin(LLM_STUDY_IDS)].copy()

    # Key characteristics for comparison
    cols = [
        "Study ID", "Short Reference", "Year", "Country",
        "Medical Specialism", "Health Condition", "AI Paradigm",
        "Algorithms Used", "PGHD Type", "Primary Purpose",
        "Performance Metrics", "Risk of Bias Tool", "Overall Risk of Bias",
    ]
    available_cols = [c for c in cols if c in llm_studies.columns]
    comparison = llm_studies[available_cols].copy()
    save_csv(comparison, OUTPUT_DIR / "llm_study_comparison.csv")

    # Get evaluations for LLM studies
    df_evals["Study_ID"] = df_evals["Evaluation ID"].str.extract(r"(S\d+)")[0]
    llm_evals = df_evals[df_evals["Study_ID"].isin(LLM_STUDY_IDS)].copy()

    eval_cols = [
        "Evaluation ID", "Task type", "Study design",
        "Major performance metric", "Best algorithm performance",
    ]
    eval_available = [c for c in eval_cols if c in llm_evals.columns]
    eval_comparison = llm_evals[eval_available].copy()
    save_csv(eval_comparison, OUTPUT_DIR / "llm_evaluation_comparison.csv")

    print(f"Found {len(llm_studies)} LLM studies with {len(llm_evals)} evaluations")
    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()