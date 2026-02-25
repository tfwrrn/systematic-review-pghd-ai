"""Summarize risk of bias assessments from bias_assessments.md."""

import re
import pandas as pd
from pathlib import Path
from _utils import save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def parse_assessments(filepath):
    """Parse all bias assessments from markdown file."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split by study headers (# Author... but not ## or # Part or # Supplement)
    pattern = r'\n(?=# [A-Z])'
    blocks = re.split(pattern, content)

    assessments = []
    for block in blocks:
        if not block.strip():
            continue
        # Skip headers like "# Part 1:" or "# Supplement S6:"
        first_line = block.strip().split('\n')[0]
        if first_line.startswith('# Part') or first_line.startswith('# Supplement'):
            continue

        assessment = parse_single_assessment(block)
        if assessment and assessment.get("tool"):
            assessments.append(assessment)

    return assessments


def parse_single_assessment(block):
    """Parse a single assessment block."""
    lines = block.strip().split('\n')
    if not lines:
        return None

    # Extract study ID from header (# Author et al. (Year))
    header = lines[0].lstrip('# ').strip()
    if not header or not re.search(r'\(\d{4}\)', header):
        return None

    study_id = header

    # Extract tool and overall rating
    tool_match = re.search(r'\*\*Tool:\*\*\s*([^|]+)\s*\|\s*\*\*Overall Rating:\*\*\s*(.+)', block)
    if not tool_match:
        return None

    tool = tool_match.group(1).strip()
    overall = tool_match.group(2).strip()

    # Extract domain ratings from table
    domains = extract_domain_ratings(block)

    return {
        "study_id": study_id,
        "tool": tool,
        "overall": overall,
        "domains": domains
    }


def extract_domain_ratings(block):
    """Extract domain ratings from markdown table."""
    domains = {}

    # Look for table rows with domain ratings
    # Pattern: | D1: Participants | High | ...
    table_pattern = r'\|\s*(D\d+[^|]*)\s*\|\s*(\w+(?:\s+\w+)?)\s*\|'
    matches = re.findall(table_pattern, block)

    for domain_name, rating in matches:
        domain_name = domain_name.strip()
        rating = rating.strip()
        # Normalize domain names
        if domain_name.startswith("D1"):
            domains["D1"] = rating
        elif domain_name.startswith("D2"):
            domains["D2"] = rating
        elif domain_name.startswith("D3"):
            domains["D3"] = rating
        elif domain_name.startswith("D4"):
            domains["D4"] = rating

    return domains


def normalize_rating(rating, for_robvis=False):
    """Normalize rating to standard categories."""
    rating_lower = str(rating).lower()
    if "high" in rating_lower:
        return "High"
    elif "low" in rating_lower or "good" in rating_lower:
        return "Low"
    elif "moderate" in rating_lower or "some" in rating_lower:
        return "Some concerns" if for_robvis else "Moderate"
    return "Unclear"


def main():
    assessments = parse_assessments(DATA_DIR / "bias_assessments.md")
    print(f"Parsed {len(assessments)} assessments")

    # Separate PROBAST from other tools
    probast = [a for a in assessments if "PROBAST" in a["tool"]]
    other = [a for a in assessments if "PROBAST" not in a["tool"]]
    print(f"PROBAST: {len(probast)}, Other tools: {len(other)}")

    # PROBAST summary stats
    if probast:
        overall_counts = {}
        for a in probast:
            rating = normalize_rating(a["overall"])
            overall_counts[rating] = overall_counts.get(rating, 0) + 1

        probast_summary = {"Total_PROBAST_assessments": len(probast)}
        for level, count in overall_counts.items():
            probast_summary[f"Overall_{level}"] = count
        save_csv(pd.DataFrame([probast_summary]), OUTPUT_DIR / "probast_summary_stats.csv")

        # Generate CSV for robvis (Study, D1, D2, D3, D4, Overall)
        robvis_data = []
        for a in probast:
            robvis_data.append({
                "Study": a["study_id"],
                "D1": normalize_rating(a["domains"].get("D1", "Unclear"), for_robvis=True),
                "D2": normalize_rating(a["domains"].get("D2", "Unclear"), for_robvis=True),
                "D3": normalize_rating(a["domains"].get("D3", "Unclear"), for_robvis=True),
                "D4": normalize_rating(a["domains"].get("D4", "Unclear"), for_robvis=True),
                "Overall": normalize_rating(a["overall"], for_robvis=True)
            })
        save_csv(pd.DataFrame(robvis_data), DATA_DIR / "probast_summary.csv")

        # Domain-level analysis
        domain_stats = []
        for domain in ["D1", "D2", "D3", "D4"]:
            ratings = [a["domains"].get(domain, "Unclear") for a in probast]
            high_count = sum(1 for r in ratings if "High" in r)
            low_count = sum(1 for r in ratings if "Low" in r)
            unclear_count = sum(1 for r in ratings if "Some" in r or "Unclear" in r or "Moderate" in r)

            domain_stats.append({
                "Domain": domain,
                "High_Risk_n": high_count,
                "High_Risk_pct": round(high_count / len(probast) * 100, 1),
                "Low_Risk_n": low_count,
                "Low_Risk_pct": round(low_count / len(probast) * 100, 1),
                "Unclear_n": unclear_count,
                "Unclear_pct": round(unclear_count / len(probast) * 100, 1),
            })
        save_csv(pd.DataFrame(domain_stats), OUTPUT_DIR / "probast_domain_summary.csv")

    # Combined risk of bias counts
    high_risk, moderate_risk, low_risk, unclear = 0, 0, 0, 0

    for a in assessments:
        rating = normalize_rating(a["overall"])
        if rating == "High":
            high_risk += 1
        elif rating == "Low":
            low_risk += 1
        elif rating == "Moderate":
            moderate_risk += 1
        else:
            unclear += 1

    total_assessed = len(assessments)

    summary = {
        "Total_studies": total_assessed,
        "Total_assessed": total_assessed,
        "High_risk_n": high_risk,
        "High_risk_pct": round(high_risk / total_assessed * 100, 1) if total_assessed else 0,
        "Moderate_risk_n": moderate_risk,
        "Moderate_risk_pct": round(moderate_risk / total_assessed * 100, 1) if total_assessed else 0,
        "Low_risk_n": low_risk,
        "Low_risk_pct": round(low_risk / total_assessed * 100, 1) if total_assessed else 0,
        "Unclear_n": unclear,
        "Unclear_pct": round(unclear / total_assessed * 100, 1) if total_assessed else 0,
    }
    save_csv(pd.DataFrame([summary]), OUTPUT_DIR / "risk_of_bias_comprehensive_summary.csv")
    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()
