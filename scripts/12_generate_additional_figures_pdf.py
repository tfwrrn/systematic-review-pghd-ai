#!/usr/bin/env python3
"""Generate Supplement S7: Additional Figures PDF."""

from fpdf import FPDF
from fpdf.enums import XPos, YPos
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).parent.parent
FIGURES_DIR = BASE_DIR / "output" / "figures"
OUTPUT_DIR = BASE_DIR / "output"

# Figure definitions: (filename, caption, description)
FIGURES = {
    "Study Characteristics": [
        ("fig_year_distribution.png", "Figure S11.1a: Publication Year Distribution",
         "Bar chart showing the temporal distribution of included studies from 2020 to 2025."),
        ("fig_country_distribution.png", "Figure S11.1b: Geographic Distribution",
         "Distribution of studies by country of origin."),
    ],
    "PGHD and AI Methods": [
        ("fig_pghd_modalities.png", "Figure S11.2a: PGHD Modalities",
         "Distribution of patient-generated health data types across studies."),
        ("fig_ai_paradigms.png", "Figure S11.2b: AI Paradigms",
         "Breakdown of artificial intelligence approaches employed."),
        ("fig_top_algorithms.png", "Figure S11.2c: Top Algorithms",
         "Frequency chart of the most commonly used algorithms."),
        ("fig_learning_setup.png", "Figure S11.2d: Learning Setup Types",
         "Distribution of supervised, unsupervised, and pretrained learning approaches."),
    ],
    "Application and Outcome Visualizations": [
        ("fig_precare_processes.png", "Figure S11.3a: Pre-Care Process Applications",
         "Bar chart showing the distribution of pre-care purposes addressed."),
        ("fig_outcomes_reporting.png", "Figure S11.3b: Outcome Domain Reporting",
         "Proportion of studies reporting each outcome domain."),
    ],
    "Evidence Gap Visualizations": [
        ("fig_evidence_gaps.png", "Figure S11.4a: Evidence Gap Analysis",
         "Visualization of key methodological gaps identified."),
    ],
    "Risk of Bias Visualizations": [
        ("probast_summary_bar.png", "Figure S11.5a: PROBAST Domain Summary",
         "Stacked bar chart summarizing risk of bias ratings across PROBAST domains."),
        ("probast_traffic_light.png", "Figure S11.5b: PROBAST Traffic Light Plot",
         "Traffic light visualization displaying domain-level risk of bias assessments."),
    ],
}


def get_image_height_for_width(img_path, target_width):
    """Calculate proportional height for a given width."""
    with Image.open(img_path) as img:
        w, h = img.size
        aspect = h / w
        return target_width * aspect


def main():
    pdf = FPDF()
    left_margin, right_margin, top_margin, bottom_margin = 20, 20, 20, 25
    pdf.set_margins(left_margin, top_margin, right_margin)
    pdf.set_auto_page_break(auto=True, margin=bottom_margin)

    page_width, page_height = 210, 297  # A4
    content_width = page_width - left_margin - right_margin
    usable_height = page_height - top_margin - bottom_margin

    # Title page
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 20)
    pdf.ln(40)
    pdf.cell(content_width, 10, "Supplement S11", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(content_width, 10, "Additional Figures", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(20)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(content_width, 6,
        "Artificial Intelligence Applications Using Patient-Generated Health Data "
        "for Pre-Care Processes in Elective Healthcare: A Systematic Review",
        align="C")

    # Add each section
    for section_name, figures in FIGURES.items():
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(0, 51, 102)
        pdf.cell(content_width, 10, section_name, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(5)

        for filename, caption, description in figures:
            fig_path = FIGURES_DIR / filename

            if not fig_path.exists():
                print(f"Warning: {fig_path} not found, skipping")
                continue

            text_height_estimate = 25
            max_img_height = usable_height - text_height_estimate - 10
            img_height_mm = get_image_height_for_width(fig_path, content_width)

            if img_height_mm > max_img_height:
                scale_factor = max_img_height / img_height_mm
                actual_width = content_width * scale_factor
                img_height_mm = max_img_height
            else:
                actual_width = content_width

            total_item_height = img_height_mm + text_height_estimate
            remaining_space = usable_height - (pdf.get_y() - top_margin)
            if total_item_height > remaining_space:
                pdf.add_page()

            pdf.set_x(left_margin)
            pdf.set_font("Helvetica", "B", 10)
            pdf.multi_cell(content_width, 5, caption)

            pdf.set_x(left_margin)
            pdf.set_font("Helvetica", "", 9)
            pdf.multi_cell(content_width, 5, description)
            pdf.ln(3)

            img_x = left_margin + (content_width - actual_width) / 2

            try:
                pdf.image(str(fig_path), x=img_x, w=actual_width)
            except Exception as e:
                print(f"Error adding {filename}: {e}")
                continue

            pdf.ln(10)

    output_path = OUTPUT_DIR / "Supplement_S11_Additional_Figures.pdf"
    pdf.output(str(output_path))
    print(f"Generated: {output_path}")


if __name__ == "__main__":
    main()
