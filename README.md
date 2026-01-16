# NYOS - Pharmaceutical Data Analysis Project

## Overview

This project contains pharmaceutical manufacturing data analysis tools and synthetic data generators based on real PQR (Product Quality Review) documentation for **ALPHA 1000 mg TABLETS**.

## Project Structure

```
├── PQR Document Alpha 1000.xls     # Real PQR data (source of truth)
├── analyze_pqr_data.py             # Analyzes real PQR data, extracts statistics
├── generate_synthetic_data.py      # Generates realistic synthetic data
├── real_data/                      # Extracted clean data from real PQR
│   ├── manufacturing_batches.csv   # 49 real batch records
│   └── parameter_statistics.json   # Statistical parameters for each metric
├── synthetic_data/                 # Generated synthetic datasets
│   ├── manufacturing_batches_*.csv # Batch records by year (2020-2025)
│   ├── qc_lab_data_ALL.csv        # QC laboratory test results
│   ├── deviations_ALL.csv         # Deviation/investigation records
│   └── summary.json               # Generation summary
└── README.md
```

## Real Data Parameters (from PQR Alpha 1000 mg)

Based on analysis of 49 actual production batches from 2000-2002:

| Parameter | Description | Mean | Std Dev | Range |
|-----------|-------------|------|---------|-------|
| Masse moy | Average Mass (g) | 1.348 | 0.005 | 1.336 - 1.366 |
| Dureté | Hardness (N) | 263.3 | 19.5 | 218 - 298 |
| Désag | Disintegration (min) | 11.3 | 2.5 | 7 - 15 |
| LOD | Loss on Drying (%) | 11.85 | 0.46 | 10.75 - 12.60 |
| pH | pH | 6.18 | 0.23 | 5.79 - 6.50 |
| ASSAY | Assay (mg) | 1001.1 | 13.1 | 960 - 1039 |
| Dissol % | Dissolution (%) | 99.6 | 1.5 | 96.2 - 103.1 |
| Rdt mél | Mixing Yield (%) | 99.6 | 0.23 | 98.9 - 100.2 |
| Rdt COMP % | Compression Yield (%) | 98.6 | 0.73 | 96.6 - 100.0 |
| Rdt Pell % | Coating Yield (%) | 99.5 | 0.30 | 98.9 - 100.3 |
| Rdt final % | Final Yield (%) | 96.8 | 1.16 | 93.6 - 98.6 |

## Usage

### 1. Analyze Real PQR Data

```bash
python3 analyze_pqr_data.py
```

This script:
- Reads the PQR Excel file
- Extracts manufacturing batch data
- Calculates statistics for all parameters
- Exports clean data to `real_data/`

### 2. Generate Synthetic Data

```bash
python3 generate_synthetic_data.py
```

This script generates:
- 6 years of batch data (2020-2025, 50 batches/year)
- QC laboratory test results
- Deviation/investigation records
- Various trend patterns (stable, improving, seasonal, degrading)

## Data Dictionary

### Manufacturing Batches

| Column | Description |
|--------|-------------|
| LOT NUMBER | Batch identifier (e.g., 4E013, 4F001) |
| MNFG DATE | Manufacturing date |
| Masse moy | Average tablet mass (g) |
| Dureté | Tablet hardness (N) |
| Désag | Disintegration time (min) |
| LOD | Loss on drying (%) |
| pH | pH value |
| ASSAY | Active ingredient content (mg) |
| Dissol % | Dissolution percentage |
| Rdt mél | Mixing yield (%) |
| Rdt COMP % | Compression yield (%) |
| Rdt Pell % | Coating yield (%) |
| Rdt final % | Final overall yield (%) |
| Status | Released / Rejected |

### QC Lab Data

| Column | Description |
|--------|-------------|
| Lot Number | Reference to batch |
| Test Date | Date of testing |
| Test Name | Type of test (Assay, Dissolution, etc.) |
| Method | Test method used |
| Result | Test result value |
| Status | Pass / Fail |
| Analyst | QC analyst ID |
| Equipment ID | Testing equipment |

### Deviations

| Column | Description |
|--------|-------------|
| Deviation ID | Unique identifier |
| Lot Number | Affected batch |
| Deviation Type | Type of issue |
| Root Cause | Determined cause |
| Impact | Minor / Major / Critical |
| Status | Open / Closed / Under Investigation |
| CAPA Required | Yes / No |

## Lot Number Convention

Format: `4XNNN` where:
- `4` = Plant/facility code
- `X` = Year code (A=2020, B=2021, C=2022, D=2023, E=2024, F=2025)
- `NNN` = Sequential batch number

## Product Specifications (Alpha 1000 mg)

- **Target Assay**: 1000 mg (±5%)
- **Dissolution**: ≥80% in 30 min
- **Disintegration**: ≤30 minutes
- **pH Range**: 5.5 - 7.0
- **Average Mass**: ~1.35 g per tablet

## Branch Information

This branch (`real-data-analysis`) contains the analysis based on real PQR data, with cleaned-up synthetic data generators that match real-world pharmaceutical manufacturing patterns.
