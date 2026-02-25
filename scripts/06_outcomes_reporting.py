"""Analyze outcomes reporting and implementation factors."""

import pandas as pd
from pathlib import Path
from _utils import count_multi_value_column, save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def count_yes_no(series):
    """Count Yes/No responses in a column."""
    series_upper = series.astype(str).str.strip().str.upper()
    yes_count = (series_upper == "YES").sum()
    no_count = (series_upper == "NO").sum()
    return {"Yes": yes_count, "No": no_count, "Other/NR": len(series) - yes_count - no_count}


def count_excluding_nr(series, delimiter=", "):
    """Count multi-value column excluding NR/N/A values."""
    from collections import Counter
    nr_values = {"NR", "N/A", "NOT REPORTED", "NA", ""}
    counter = Counter()
    for value in series:
        if pd.isna(value) or str(value).strip() == "":
            continue
        parsed = [v.strip() for v in str(value).split(delimiter) if v.strip().upper() not in nr_values]
        counter.update(parsed)
    return counter


def count_studies_with_data(series):
    """Count studies with non-NR data."""
    return series.notna() & (series != "") & (~series.astype(str).str.upper().str.strip().isin(["NR", "N/A", "NOT REPORTED"]))


def main():
    df = pd.read_excel(DATA_DIR / "extracted_studies.xlsx")
    n = len(df)
    print(f"Loaded {n} studies")

    # Outcome types
    clinical = count_yes_no(df["Clinical/health Outcomes Reported"])
    equity = count_yes_no(df["Equity/fairness Outcomes Reported"])
    operational = count_yes_no(df["Operational and Economic Outcomes Reported"])
    user = count_yes_no(df["User Perspectives Reported"])
    org = count_yes_no(df["Organisational readiness discussed"])

    # Summary table
    outcomes_df = pd.DataFrame({
        "Outcome_Type": ["Clinical/health", "Equity/fairness", "Operational/economic", "User perspectives", "Organizational readiness"],
        "Studies_Reporting": [clinical["Yes"], equity["Yes"], operational["Yes"], user["Yes"], org["Yes"]],
        "Percentage": [round(clinical["Yes"]/n*100, 1), round(equity["Yes"]/n*100, 1), round(operational["Yes"]/n*100, 1), round(user["Yes"]/n*100, 1), round(org["Yes"]/n*100, 1)]
    })
    save_csv(outcomes_df, OUTPUT_DIR / "outcomes_reporting_summary.csv")

    # Implementation barriers
    barrier_counts = count_multi_value_column(df["Barriers to Implementation / Limitations"])
    barrier_df = pd.DataFrame(barrier_counts.most_common(), columns=["Barrier", "Count"])
    barrier_df["Percentage"] = (barrier_df["Count"] / n * 100).round(1)
    save_csv(barrier_df, OUTPUT_DIR / "implementation_barriers.csv")

    # Implementation facilitators
    facilitator_counts = count_multi_value_column(df["Facilitators for implementation"])
    facilitator_df = pd.DataFrame(facilitator_counts.most_common(), columns=["Facilitator", "Count"])
    facilitator_df["Percentage"] = (facilitator_df["Count"] / n * 100).round(1)
    save_csv(facilitator_df, OUTPUT_DIR / "implementation_facilitators.csv")

    # Equity risks
    equity_risk_counts = count_excluding_nr(df["Equity Risks"])
    equity_risk_df = pd.DataFrame(equity_risk_counts.most_common(), columns=["Equity_Risk", "Count"])
    equity_risk_df["Percentage"] = (equity_risk_df["Count"] / n * 100).round(1)
    save_csv(equity_risk_df, OUTPUT_DIR / "equity_risks.csv")
    studies_with_risks = count_studies_with_data(df["Equity Risks"]).sum()

    # Regulatory and ethical context
    regulatory_counts = count_excluding_nr(df["Regulatory & ethical context"])
    regulatory_df = pd.DataFrame(regulatory_counts.most_common(), columns=["Context", "Count"])
    regulatory_df["Percentage"] = (regulatory_df["Count"] / n * 100).round(1)
    save_csv(regulatory_df, OUTPUT_DIR / "regulatory_ethical_context.csv")
    studies_with_regulatory = count_studies_with_data(df["Regulatory & ethical context"]).sum()

    # Reporting standards
    reporting_counts = count_excluding_nr(df["Reporting Standards"])
    if reporting_counts:
        reporting_df = pd.DataFrame(reporting_counts.most_common(), columns=["Standard", "Count"])
        reporting_df["Percentage"] = (reporting_df["Count"] / n * 100).round(1)
        save_csv(reporting_df, OUTPUT_DIR / "reporting_standards.csv")
    studies_with_standards = count_studies_with_data(df["Reporting Standards"]).sum()

    # Future work
    future_counts = count_multi_value_column(df["Future Work"])
    future_df = pd.DataFrame(future_counts.most_common(), columns=["Future_Work", "Count"])
    future_df["Percentage"] = (future_df["Count"] / n * 100).round(1)
    save_csv(future_df, OUTPUT_DIR / "future_work.csv")

    # Comprehensive summary
    summary = {
        "Total_studies": n,
        "Clinical_outcomes_n": clinical["Yes"],
        "Clinical_outcomes_pct": round(clinical["Yes"] / n * 100, 1),
        "Equity_outcomes_n": equity["Yes"],
        "Equity_outcomes_pct": round(equity["Yes"] / n * 100, 1),
        "Operational_outcomes_n": operational["Yes"],
        "Operational_outcomes_pct": round(operational["Yes"] / n * 100, 1),
        "User_perspectives_n": user["Yes"],
        "User_perspectives_pct": round(user["Yes"] / n * 100, 1),
        "Organizational_readiness_n": org["Yes"],
        "Organizational_readiness_pct": round(org["Yes"] / n * 100, 1),
        "Equity_risks_discussed_n": studies_with_risks,
        "Regulatory_context_n": studies_with_regulatory,
        "Reporting_standards_n": studies_with_standards,
    }
    save_csv(pd.DataFrame([summary]), OUTPUT_DIR / "outcomes_comprehensive_summary.csv")
    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()
