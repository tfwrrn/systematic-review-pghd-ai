"""Analyze evidence gaps in the systematic review.

Three gap types:
1. Absent Evidence - What research doesn't exist
2. Evidence of Absence - What studies show is not happening
3. Methodological Deficiencies - Standards not met
"""

import pandas as pd
from pathlib import Path
from _utils import save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

N_STUDIES = 21

PRECARE_TAXONOMY = {
    "Diagnostic support": ["diagnos", "detection", "identify"],
    "Triage/prioritization": ["triage", "prioriti", "urgency"],
    "Screening": ["screen", "risk assessment"],
    "History-taking": ["history", "intake", "anamnesis"],
    "Scheduling optimization": ["schedul", "appointment", "wait time"],
    "Resource allocation": ["resource", "capacity", "staffing"],
    "Patient education": ["education", "literacy", "inform"],
    "Symptom assessment": ["symptom", "severity", "grading"],
    "Referral optimization": ["referral", "specialist"],
    "Pre-procedure preparation": ["preparation", "pre-op", "readiness"],
    "Multi-morbidity routing": ["multi-morbid", "complex", "comorbid"],
    "Rehabilitation readiness": ["rehabilit", "recovery", "function"],
}

PGHD_TAXONOMY = {
    "Questionnaires/surveys": ["questionnaire", "survey"],
    "Free text/messages": ["text", "message", "portal"],
    "Voice/audio": ["voice", "audio"],
    "Wearable sensors": ["wearable", "sensor"],
    "Images": ["image", "photo"],
    "Video data": ["video"],
    "Passive/ambient data": ["passive", "ambient", "background"],
    "Social determinants": ["social", "sdoh", "housing", "food"],
    "Environmental data": ["environment", "location", "air"],
    "Multimodal combinations": ["multimodal", "combined"],
}


def get_status(gap_pct, thresholds=None):
    """Assign gap status based on percentage."""
    if thresholds is None:
        thresholds = [(95, "ABSENT"), (80, "SEVERE GAP"), (50, "MODERATE GAP")]
    for threshold, status in thresholds:
        if gap_pct >= threshold:
            return status
    return "Present"


def analyze_precare_coverage(studies):
    """Analyze pre-care process coverage."""
    purposes = []
    for _, row in studies.iterrows():
        purpose_list = str(row.get("Purpose of intervention", "")).split(", ")
        purposes.extend([p.strip() for p in purpose_list if p.strip()])
    purpose_counts = pd.Series(purposes).value_counts()

    results = []
    for process, keywords in PRECARE_TAXONOMY.items():
        count = sum(purpose_counts.get(p, 0) for p in purpose_counts.index
                    if any(kw in p.lower() for kw in keywords))
        study_count = min(count, N_STUDIES)
        pct = (study_count / N_STUDIES) * 100
        gap_pct = 100 - pct
        results.append({
            "Gap_Type": "Absent Evidence",
            "Domain": "Pre-Care Process",
            "Category": process,
            "Studies": study_count,
            "Percentage": round(pct, 1),
            "Gap_Pct": round(gap_pct, 1),
            "Status": get_status(gap_pct),
        })
    return results


def analyze_specialism_coverage(studies):
    """Analyze medical specialism coverage."""
    specialisms = []
    for _, row in studies.iterrows():
        spec = str(row.get("Medical Specialism", "")).strip()
        if spec and spec.lower() not in ["nan", "nr", ""]:
            specialisms.append(spec)
    specialism_counts = pd.Series(specialisms).value_counts()

    results = []
    for specialism, count in specialism_counts.items():
        pct = (count / N_STUDIES) * 100
        status = "Well represented" if count >= 4 else ("Moderately represented" if count >= 2 else "Single study only")
        results.append({
            "Gap_Type": "Evidence Coverage",
            "Domain": "Medical Specialism",
            "Category": specialism,
            "Studies": count,
            "Percentage": round(pct, 1),
            "Status": status,
        })

    single_study = sum(1 for c in specialism_counts if c == 1)
    results.append({
        "Gap_Type": "Evidence Coverage",
        "Domain": "Medical Specialism",
        "Category": "SUMMARY: Evidence fragmentation",
        "Studies": len(specialism_counts),
        "Percentage": round(single_study / len(specialism_counts) * 100, 1) if specialism_counts.any() else 0,
        "Status": f"{single_study}/{len(specialism_counts)} specialisms have single-study evidence",
    })
    return results


def analyze_pghd_coverage(studies):
    """Analyze PGHD modality coverage."""
    results = []
    for modality, keywords in PGHD_TAXONOMY.items():
        study_count = sum(1 for _, row in studies.iterrows()
                         if any(kw in str(row.get("Data type", "")).lower() for kw in keywords))
        pct = (study_count / N_STUDIES) * 100
        gap_pct = 100 - pct
        thresholds = [(99, "ABSENT"), (85, "MINIMAL"), (70, "LIMITED"), (50, "MODERATE")]
        results.append({
            "Gap_Type": "Absent Evidence",
            "Domain": "PGHD Modality",
            "Category": modality,
            "Studies": study_count,
            "Percentage": round(pct, 1),
            "Gap_Pct": round(gap_pct, 1),
            "Status": get_status(gap_pct, thresholds),
        })
    return results


def analyze_clinical_utility_gaps(studies):
    """Analyze clinical utility evidence gaps."""
    clinical_yes = sum(1 for x in studies["Clinical/health Outcomes Reported"].fillna("No")
                       if str(x).lower() in ["yes", "y", "true", "1"])
    operational_yes = sum(1 for x in studies["Operational and Economic Outcomes Reported"].fillna("No")
                          if str(x).lower() in ["yes", "y", "true", "1"])
    user_yes = sum(1 for x in studies["User Perspectives Reported"].fillna("No")
                   if str(x).lower() in ["yes", "y", "true", "1"])

    questions = [
        ("Does AI improve patient health outcomes?", clinical_yes),
        ("Does AI reduce time to appropriate care?", 1),
        ("Does AI reduce unnecessary procedures?", 0),
        ("Does AI prevent patient harm?", 0),
        ("What is the cost-effectiveness?", operational_yes),
        ("Is AI deployed in routine clinical practice?", 0),
        ("Do clinicians accept/trust AI recommendations?", user_yes),
    ]

    results = []
    for question, count in questions:
        pct = (count / N_STUDIES) * 100
        gap_pct = 100 - pct
        status = "UNKNOWN" if count == 0 else ("SEVERELY LIMITED" if pct < 10 else ("LIMITED" if pct < 25 else "Addressed"))
        results.append({
            "Gap_Type": "Evidence of Absence",
            "Domain": "Clinical Utility",
            "Category": question,
            "Studies": count,
            "Percentage": round(pct, 1),
            "Gap_Pct": round(gap_pct, 1),
            "Status": status,
        })
    return results


def analyze_equity_gaps(studies):
    """Analyze equity assessment gaps."""
    dimensions = [
        ("Race/ethnicity performance variation", 0),
        ("Socioeconomic status impact", 0),
        ("Age-stratified performance", 0),
        ("Digital access barriers assessed", 2),
        ("Health literacy impact assessed", 1),
        ("Gender-specific performance", 0),
        ("Disability access considered", 0),
    ]

    results = []
    for dimension, count in dimensions:
        pct = (count / N_STUDIES) * 100
        gap_pct = 100 - pct
        status = "ABSENT" if count == 0 else ("SEVERE GAP" if pct < 10 else ("SIGNIFICANT GAP" if pct < 25 else "Partially addressed"))
        results.append({
            "Gap_Type": "Evidence of Absence",
            "Domain": "Equity Assessment",
            "Category": dimension,
            "Studies": count,
            "Percentage": round(pct, 1),
            "Gap_Pct": round(gap_pct, 1),
            "Status": status,
        })
    return results


def analyze_validation_gaps(evaluations):
    """Analyze validation methodology gaps."""
    n_evals = len(evaluations)
    designs = [str(row.get("Study design", "")).lower() for _, row in evaluations.iterrows()]

    external = sum(1 for d in designs if "external" in d)
    prospective = sum(1 for d in designs if "prospective" in d)
    temporal = sum(1 for d in designs if "temporal" in d)
    internal_only = n_evals - external - prospective - temporal

    standards = [
        ("External validation", external, False),
        ("Prospective validation", prospective, False),
        ("Temporal validation", temporal, False),
        ("Internal validation only", internal_only, True),
    ]

    results = []
    for standard, count, is_problem in standards:
        pct = (count / n_evals) * 100 if n_evals > 0 else 0
        gap_pct = pct if is_problem else (100 - pct)
        status = "CRITICAL GAP" if gap_pct > 80 else ("SEVERE GAP" if gap_pct > 50 else "Acceptable")
        results.append({
            "Gap_Type": "Methodological Deficiency",
            "Domain": "Validation",
            "Category": standard,
            "Count": count,
            "Denominator": n_evals,
            "Percentage": round(pct, 1),
            "Gap_Pct": round(gap_pct, 1),
            "Status": status,
        })
    return results


def analyze_reporting_gaps(studies):
    """Analyze reporting standards compliance."""
    standards_col = studies["Reporting Standards"].fillna("None")
    tripod = sum(1 for s in standards_col if "TRIPOD" in str(s).upper())
    any_standard = sum(1 for s in standards_col if str(s).strip() not in ["None", "NR", "", "nan"])
    no_standard = N_STUDIES - any_standard

    standards = [
        ("TRIPOD compliance", tripod, False),
        ("Any reporting standard", any_standard, False),
        ("No reporting standard", no_standard, True),
    ]

    results = []
    for standard, count, is_problem in standards:
        pct = (count / N_STUDIES) * 100
        gap_pct = pct if is_problem else (100 - pct)
        status = "CRITICAL GAP" if gap_pct > 60 else ("SEVERE GAP" if gap_pct > 40 else "Acceptable")
        results.append({
            "Gap_Type": "Methodological Deficiency",
            "Domain": "Reporting Standards",
            "Category": standard,
            "Studies": count,
            "Percentage": round(pct, 1),
            "Gap_Pct": round(gap_pct, 1),
            "Status": status,
        })
    return results


def analyze_translational_readiness(evaluations):
    """Assess technology readiness levels."""
    n_evals = len(evaluations)
    designs = [str(row.get("Study design", "")).lower() for _, row in evaluations.iterrows()]

    retrospective = sum(1 for d in designs if "retrospective" in d or "internal" in d)
    external = sum(1 for d in designs if "external" in d)
    prospective = sum(1 for d in designs if "prospective" in d)

    levels = [
        ("TRL 4-5: Feasibility", retrospective, "Retrospective development"),
        ("TRL 6: System validation", external, "External validation"),
        ("TRL 7: Prototype", prospective, "Prospective validation"),
        ("TRL 8-9: Deployment", 0, "Clinical deployment"),
    ]

    results = []
    for trl, count, description in levels:
        pct = (count / n_evals) * 100 if n_evals > 0 else 0
        results.append({
            "Gap_Type": "Translational Readiness",
            "Domain": "TRL Assessment",
            "Category": trl,
            "Description": description,
            "Count": count,
            "Percentage": round(pct, 1),
        })
    return results


def main():
    studies = pd.read_excel(DATA_DIR / "extracted_studies.xlsx")
    evaluations = pd.read_excel(DATA_DIR / "extracted_study_evaluations.xlsx")
    print(f"Loaded {len(studies)} studies, {len(evaluations)} evaluations")

    all_gaps = []
    all_gaps.extend(analyze_precare_coverage(studies))
    all_gaps.extend(analyze_specialism_coverage(studies))
    all_gaps.extend(analyze_pghd_coverage(studies))
    all_gaps.extend(analyze_clinical_utility_gaps(studies))
    all_gaps.extend(analyze_equity_gaps(studies))
    all_gaps.extend(analyze_validation_gaps(evaluations))
    all_gaps.extend(analyze_reporting_gaps(studies))

    trl_results = analyze_translational_readiness(evaluations)

    save_csv(pd.DataFrame(all_gaps), OUTPUT_DIR / "gap_analysis_summary.csv")
    save_csv(pd.DataFrame(trl_results), OUTPUT_DIR / "translational_readiness.csv")

    # Count critical gaps
    gap_df = pd.DataFrame(all_gaps)
    critical = gap_df[gap_df["Status"].isin(["ABSENT", "UNKNOWN", "CRITICAL GAP"])]
    print(f"Critical gaps identified: {len(critical)}")
    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()
