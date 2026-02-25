"""Analyze PGHD types, data collection methods, and patient populations."""

import pandas as pd
from pathlib import Path
from _utils import count_multi_value_column, parse_multi_value, save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    df = pd.read_excel(DATA_DIR / "extracted_studies.xlsx")
    n = len(df)
    print(f"Loaded {n} studies")

    # PGHD types
    pghd_counts = count_multi_value_column(df["Data type"])
    pghd_df = pd.DataFrame(pghd_counts.most_common(), columns=["PGHD_Type", "Count"])
    pghd_df["Percentage"] = (pghd_df["Count"] / n * 100).round(1)
    save_csv(pghd_df, OUTPUT_DIR / "pghd_types_distribution.csv")

    # Data collection interfaces
    interface_counts = count_multi_value_column(df["Data collection interfaces"])
    interface_df = pd.DataFrame(interface_counts.most_common(), columns=["Interface", "Count"])
    interface_df["Percentage"] = (interface_df["Count"] / n * 100).round(1)
    save_csv(interface_df, OUTPUT_DIR / "data_collection_interfaces.csv")

    # PGHD by year crosstab
    rows = []
    for _, row in df.iterrows():
        for pt in parse_multi_value(row["Data type"]):
            rows.append({"Year": row["Publication Year"], "PGHD_Type": pt})
    if rows:
        crosstab = pd.crosstab(pd.DataFrame(rows)["Year"], pd.DataFrame(rows)["PGHD_Type"])
        crosstab.to_csv(OUTPUT_DIR / "pghd_by_year.csv")

    # Summary by category
    categories = [
        ("Questionnaire/survey responses", "Questionnaire"),
        ("Free text/portal messages", "Free text"),
        ("Voice/audio recordings", "Voice|Audio"),
        ("Wearable sensor data", "Wearable"),
        ("Smartphone images", "Image"),
    ]
    summary = []
    for label, pattern in categories:
        count = len(df[df["Data type"].str.contains(pattern, na=False, case=False)])
        summary.append({"PGHD_Category": label, "Study_Count": count, "Percentage": round(count/n*100, 1)})
    save_csv(pd.DataFrame(summary), OUTPUT_DIR / "pghd_summary.csv")

    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()
