"""Analyze study characteristics: year, geography, specialisms, conditions."""

import pandas as pd
from pathlib import Path
from _utils import count_multi_value_column, save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    df = pd.read_excel(DATA_DIR / "extracted_studies.xlsx")
    n = len(df)
    print(f"Loaded {n} studies")

    # Publication year
    year_counts = df["Publication Year"].value_counts().sort_index()
    year_df = year_counts.reset_index()
    year_df.columns = ["Year", "Count"]
    year_df["Percentage"] = (year_df["Count"] / n * 100).round(1)
    save_csv(year_df, OUTPUT_DIR / "year_distribution.csv")

    # Countries
    country_counts = count_multi_value_column(df["Countries"])
    country_df = pd.DataFrame(country_counts.most_common(), columns=["Country", "Count"])
    country_df["Percentage"] = (country_df["Count"] / n * 100).round(1)
    save_csv(country_df, OUTPUT_DIR / "country_distribution.csv")

    # Medical specialisms
    spec_counts = count_multi_value_column(df["Medical Specialism"])
    spec_df = pd.DataFrame(spec_counts.most_common(), columns=["Specialism", "Count"])
    spec_df["Percentage"] = (spec_df["Count"] / n * 100).round(1)
    save_csv(spec_df, OUTPUT_DIR / "medical_specialism_distribution.csv")

    # Health conditions
    cond_counts = count_multi_value_column(df["Health conditions"])
    cond_df = pd.DataFrame(cond_counts.most_common(), columns=["Condition", "Count"])
    cond_df["Percentage"] = (cond_df["Count"] / n * 100).round(1)
    save_csv(cond_df, OUTPUT_DIR / "health_conditions_distribution.csv")

    # Journals
    journal_df = df["Journal"].value_counts().reset_index()
    journal_df.columns = ["Journal", "Count"]
    save_csv(journal_df, OUTPUT_DIR / "journal_distribution.csv")

    # Patient population
    def parse_pop(v):
        if pd.isna(v) or str(v).strip().upper() == "NR":
            return None
        try:
            return int(str(v).replace(",", ""))
        except ValueError:
            return None

    pop_numeric = df["Patient population (N)"].apply(parse_pop)
    pop_df = pd.DataFrame({
        "Study ID": df["Study ID"],
        "Authors": df["Authors"],
        "Patient population (N)": df["Patient population (N)"],
        "Numeric value": pop_numeric
    })
    save_csv(pop_df, OUTPUT_DIR / "patient_population.csv")

    # Summary
    reported = pop_numeric.dropna()
    summary = {
        "Total studies": n,
        "Publication year range": f"{df['Publication Year'].min()}-{df['Publication Year'].max()}",
        "Unique countries": len(country_counts),
        "Unique specialisms": len(spec_counts),
        "Unique conditions": len(cond_counts),
        "Unique journals": len(df["Journal"].unique()),
        "Studies reporting population": len(reported),
        "Population range": f"{int(reported.min())}-{int(reported.max())}" if len(reported) > 0 else "N/A",
        "Population median": int(reported.median()) if len(reported) > 0 else "N/A",
    }
    save_csv(pd.DataFrame([summary]), OUTPUT_DIR / "study_characteristics_summary.csv")

    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()
