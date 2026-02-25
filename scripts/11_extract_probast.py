"""Extract PROBAST domain ratings from Supplement S6 for robvis visualization."""

import re
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
S6_FILE = BASE_DIR / "data" / "bias_assessments.md"
OUTPUT_FILE = BASE_DIR / "data" / "probast_summary.csv"


def normalize_rating(rating_text):
    """Convert rating formats to robvis standard: Low, High, Some concerns."""
    if not rating_text:
        return "Unclear"
    rating_lower = rating_text.lower().strip()
    if "high" in rating_lower:
        return "High"
    elif "low" in rating_lower:
        return "Low"
    elif "moderate" in rating_lower or "some" in rating_lower:
        return "Some concerns"
    return "Unclear"


def parse_probast_entries(content):
    """Parse PROBAST assessment entries from Supplement S6."""
    part1_match = re.search(
        r'# Part 1: PROBAST\+AI Assessments.*?\n(.*?)(?=# Part 2:|$)',
        content, re.DOTALL
    )
    if not part1_match:
        print("ERROR: Could not find Part 1 in S6")
        return []

    part1_text = part1_match.group(1)
    entries = re.split(r'\n(?=# [A-Z])', part1_text)

    results = []
    for entry in entries:
        entry = entry.strip()
        if not entry:
            continue

        heading_match = re.match(r'^# (.+?\(\d{4}\))', entry)
        if not heading_match:
            continue
        study_name = heading_match.group(1).strip()

        overall_match = re.search(r'\*\*Overall Rating:\*\*\s*(.+?)$', entry, re.MULTILINE)
        overall = "Unclear"
        if overall_match:
            overall = normalize_rating(overall_match.group(1))

        domains = {}
        for d in range(1, 5):
            domain_match = re.search(
                rf'\|\s*D{d}:\s*\w+\s*\|\s*(\w[\w\s]*?)\s*\|',
                entry
            )
            if domain_match:
                domains[f"D{d}"] = normalize_rating(domain_match.group(1))
            else:
                domains[f"D{d}"] = "Unclear"

        if overall == "Unclear":
            ratings = list(domains.values())
            if "High" in ratings:
                overall = "High"
            elif "Some concerns" in ratings:
                overall = "Some concerns"
            elif all(r == "Low" for r in ratings):
                overall = "Low"

        results.append({
            "Study": study_name,
            "D1": domains["D1"],
            "D2": domains["D2"],
            "D3": domains["D3"],
            "D4": domains["D4"],
            "Overall": overall,
        })

    return results


def main():
    if not S6_FILE.exists():
        print(f"ERROR: {S6_FILE} not found")
        return

    with open(S6_FILE, 'r', encoding='utf-8') as f:
        content = f.read()

    results = parse_probast_entries(content)

    for r in results:
        print(f"  {r['Study']}: D1={r['D1']}, D2={r['D2']}, D3={r['D3']}, D4={r['D4']}, Overall={r['Overall']}")

    robvis_columns = ["Study", "D1", "D2", "D3", "D4", "Overall"]
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=robvis_columns, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(results)
    print(f"\nWrote {len(results)} PROBAST assessments to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()