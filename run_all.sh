#!/bin/bash
# ==============================================================================
# Run All Analysis Scripts
# Supplement S8: AI Applications Using PGHD for Pre-Care Processes
# ==============================================================================
#
# Prerequisites:
#   Python 3.12+  — https://www.python.org/downloads/
#   uv            — https://docs.astral.sh/uv/getting-started/installation/
#   R 4.0+        — https://cran.r-project.org/ (with robvis, PRISMA2020, ggplot2, tidyr, dplyr)
#
# Setup:
#   cd <project-root>
#   uv sync            # creates .venv and installs Python dependencies
#   ./run_all.sh       # run from the analyses/ directory
#
# ==============================================================================

set -e  # Exit on error

echo "=============================================="
echo "Running all analysis scripts"
echo "=============================================="

# Change to scripts directory
cd "$(dirname "$0")/scripts"

echo ""
echo "[1/13] PRISMA Flow Diagram (R)"
Rscript 00_prisma_flow_diagram.R

echo ""
echo "[2/13] Study Characteristics"
uv run python 01_study_characteristics.py

echo ""
echo "[3/13] PGHD Analysis"
uv run python 02_pghd_analysis.py

echo ""
echo "[4/13] AI Methods Analysis"
uv run python 03_ai_methods_analysis.py

echo ""
echo "[5/13] Pre-Care Processes"
uv run python 04_precare_processes.py

echo ""
echo "[6/13] Performance Metrics"
uv run python 05_performance_metrics.py

echo ""
echo "[7/13] Outcomes Reporting"
uv run python 06_outcomes_reporting.py

echo ""
echo "[8/13] Risk of Bias Summary"
uv run python 07_risk_of_bias_summary.py

echo ""
echo "[9/13] Gap Analysis"
uv run python 08_gap_analysis.py

echo ""
echo "[10/13] All Plotly Figures"
uv run python 09_fig_all_plotly.py

echo ""
echo "[11/13] Gap Analysis Figures"
uv run python 10_fig_gap_analysis.py

echo ""
echo "[12/13] ROBVIS Figures (R)"
Rscript 11_robvis_figures.R

echo ""
echo "[13/13] Additional Figures PDF"
uv run python 12_generate_additional_figures_pdf.py

echo ""
echo "=============================================="
echo "All analyses complete!"
echo "=============================================="
echo ""
echo "Outputs:"
echo "  - Tables: output/tables/"
echo "  - Figures: output/figures/"
