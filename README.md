# Analysis Scripts for Systematic Review

**Artificial Intelligence Applications Using Patient-Generated Health Data for Pre-Care Processes in Elective Healthcare: A Systematic Review**

Warren T, van der Weegen W, Kool RB, Hoogendoorn M, Timmers T.

## Overview

This repository contains the analysis scripts and input data used to generate the figures, tables, and statistics reported in the systematic review. These materials correspond to Supplement S7 of the published manuscript.

## Structure

```
scripts/     Analysis scripts (Python and R), numbered 00-14
data/        Input data files (extracted study data)
run_all.sh   Script to run the full analysis pipeline
```

## Requirements

- Python 3.12+ (managed with [uv](https://docs.astral.sh/uv/))
- R 4.0+ (for PRISMA flow diagram and robvis figures)

## Usage

```bash
uv sync
cd scripts
uv run python 01_study_characteristics.py
```

Or run the full pipeline:

```bash
cd scripts && ../run_all.sh
```

## License

These scripts are provided for transparency and reproducibility of the systematic review findings.