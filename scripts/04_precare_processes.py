"""Analyze pre-care process types and clinical applications."""

import pandas as pd
from pathlib import Path
from _utils import count_multi_value_column, parse_multi_value, save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PRECARE_CATEGORIES = {
    "Risk Prediction/Assessment": ["Risk prediction", "Risk assessment"],
    "Screening": ["Screening tool", "Self-assessment"],
    "Triage/Prioritization": ["Triage", "Prioritization", "Referral"],
    "Diagnostic Support": ["Diagnostic support", "time to diagnosis", "Classification"],
    "Patient Communication": ["Message optimization", "Communication"],
    "Clinical Decision Support": ["Decision support", "Treatment recommendation"],
}


def main():
    df = pd.read_excel(DATA_DIR / "extracted_studies.xlsx")
    n = len(df)
    print(f"Loaded {n} studies")

    # Purpose of intervention
    purpose_counts = count_multi_value_column(df["Purpose of intervention"])
    purpose_df = pd.DataFrame(purpose_counts.most_common(), columns=["Purpose", "Count"])
    purpose_df["Percentage"] = (purpose_df["Count"] / n * 100).round(1)
    save_csv(purpose_df, OUTPUT_DIR / "purpose_of_intervention.csv")

    # Pre-care categories
    cat_counts = {}
    for cat, keywords in PRECARE_CATEGORIES.items():
        count = sum(c for p, c in purpose_counts.items() if any(kw.lower() in p.lower() for kw in keywords))
        cat_counts[cat] = count
    cat_df = pd.DataFrame([(k, v) for k, v in cat_counts.items()], columns=["Category", "Count"])
    cat_df["Percentage"] = (cat_df["Count"] / n * 100).round(1)
    cat_df = cat_df.sort_values("Count", ascending=False)
    save_csv(cat_df, OUTPUT_DIR / "precare_categories.csv")

    # Purpose by specialism crosstab
    rows = []
    for _, row in df.iterrows():
        for spec in parse_multi_value(row["Medical Specialism"]):
            for purpose in parse_multi_value(row["Purpose of intervention"]):
                rows.append({"Specialism": spec, "Purpose": purpose})
    if rows:
        pd.crosstab(pd.DataFrame(rows)["Specialism"], pd.DataFrame(rows)["Purpose"]).to_csv(OUTPUT_DIR / "purpose_by_specialism.csv")

    # Purpose by PGHD type
    rows = []
    for _, row in df.iterrows():
        for pghd in parse_multi_value(row["Data type"]):
            for purpose in parse_multi_value(row["Purpose of intervention"]):
                rows.append({"PGHD_Type": pghd, "Purpose": purpose})
    if rows:
        pd.crosstab(pd.DataFrame(rows)["PGHD_Type"], pd.DataFrame(rows)["Purpose"]).to_csv(OUTPUT_DIR / "purpose_by_pghd_type.csv")

    # Study details
    details = []
    for _, row in df.iterrows():
        purposes = parse_multi_value(row["Purpose of intervention"])
        details.append({
            "Study_ID": row["Study ID"],
            "Title": str(row["TItle"])[:50],
            "Purposes": "; ".join(purposes),
            "Num_Purposes": len(purposes),
        })
    save_csv(pd.DataFrame(details), OUTPUT_DIR / "study_purposes_detail.csv")

    # Summary
    summary = [
        ("Risk prediction/assessment", "Risk"),
        ("Screening/self-assessment", "Screening|Self-assessment"),
        ("Triage/referral", "Triage|Referral"),
        ("Diagnostic support", "Diagnostic|diagnosis"),
    ]
    rows = []
    for label, pattern in summary:
        count = len(df[df["Purpose of intervention"].str.contains(pattern, na=False, case=False)])
        rows.append({"Pre_Care_Process": label, "Study_Count": count, "Percentage": round(count/n*100, 1)})
    save_csv(pd.DataFrame(rows), OUTPUT_DIR / "precare_summary.csv")

    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()
