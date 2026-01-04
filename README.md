# NYOS APR - Synthetic Pharmaceutical Data Generator

## Overview

This project generates comprehensive synthetic data for pharmaceutical **Annual Product Review (APR)** analysis. The data simulates 6 years (2020-2025) of manufacturing, quality control, and regulatory documentation for **Paracetamol 500mg Tablets**.

**Purpose:** Training LLMs and demonstrating AI-driven pharmaceutical analytics for the NYOS APR platform.

---

## Table of Contents

1. [Quick Start](#quick-start)
2. [Project Structure](#project-structure)
3. [Data Generation Scripts](#data-generation-scripts)
4. [Generated Datasets](#generated-datasets)
5. [Hidden Scenarios](#hidden-scenarios)
6. [Customization Guide](#customization-guide)
7. [Usage Examples](#usage-examples)
8. [Technical Reference](#technical-reference)

---

## Quick Start

### Prerequisites
```bash
# Python 3.10+ required
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

pip install pandas numpy faker
```

### Generate All Data
```bash
# Run each script in order (or run individually as needed)
python generate_comprehensive_apr_data.py   # Manufacturing data
python generate_qc_data.py                  # QC lab data
python generate_stability_data.py           # Stability testing
python generate_environmental_data.py       # Environmental monitoring
python generate_complaints_data.py          # Customer complaints
python generate_capa_data.py                # CAPA records
python generate_raw_materials_data.py       # Raw materials & suppliers
python generate_equipment_data.py           # Calibration & maintenance
python generate_batch_release_data.py       # Batch release decisions
python generate_master_summary.py           # Summary & documentation
```

### Output Location
All generated CSV files are saved to: `./apr_data/`

---

## Project Structure

```
NYOS/
├── README.md                              # This file
├── apr_data/                              # Generated data output
│   ├── manufacturing_extended_*.csv       # Manufacturing records
│   ├── qc_lab_extended_*.csv              # QC testing results
│   ├── stability_data_*.csv               # Stability studies
│   ├── environmental_monitoring_*.csv     # Clean room data
│   ├── customer_complaints_*.csv          # Market complaints
│   ├── capa_records_*.csv                 # CAPA tracking
│   ├── raw_materials_*.csv                # Incoming materials
│   ├── supplier_performance_*.csv         # Supplier metrics
│   ├── equipment_calibration_*.csv        # Calibration records
│   ├── preventive_maintenance_*.csv       # PM records
│   ├── batch_release_*.csv                # Release decisions
│   ├── README.md                          # Data documentation
│   ├── _data_index.csv                    # File inventory
│   ├── _hidden_scenarios.csv              # Scenario documentation
│   └── _apr_kpis.csv                      # Key metrics summary
│
├── generate_comprehensive_apr_data.py     # Manufacturing generator
├── generate_qc_data.py                    # QC lab generator
├── generate_stability_data.py             # Stability generator
├── generate_environmental_data.py         # Environmental generator
├── generate_complaints_data.py            # Complaints generator
├── generate_capa_data.py                  # CAPA generator
├── generate_raw_materials_data.py         # Materials generator
├── generate_equipment_data.py             # Equipment generator
├── generate_batch_release_data.py         # Batch release generator
├── generate_master_summary.py             # Summary generator
│
└── .venv/                                 # Python virtual environment
```

---

## Data Generation Scripts

### 1. `generate_comprehensive_apr_data.py`
**Purpose:** Generates manufacturing batch records with full Critical Process Parameters (CPPs)

**Data Generated:**
- 60 columns per batch record
- ~7,000-7,300 batches per year
- Covers entire tablet manufacturing process

**Key Features:**
| Category | Parameters |
|----------|------------|
| Dispensing | API weight, excipient weight, room conditions |
| Granulation | Mixing time, binder volume, impeller/chopper speed, endpoint torque |
| Drying | Inlet/outlet temp, air flow, LOD, drying time |
| Milling | Screen size, speed, temperature rise |
| Blending | Time, speed, blend uniformity |
| Compression | Pre/main compression force, turret speed, hardness, weight, thickness |
| IPC | Friability, disintegration, weight variation |
| Yield | Theoretical vs actual tablets, yield percentage |
| Downtime | Unplanned stops, reasons, duration |

**Hidden Scenarios Embedded:**
- 2020: COVID-19 reduced production (March-May)
- 2021: Press-A degradation (Sept-Nov)
- 2024: Seasonal temperature effect (July-Aug)
- 2025: Press-B drift (Aug 1-15)

**Customization:**
```python
# Change production volume
BATCHES_PER_YEAR = {2020: 6779, 2021: 7300, ...}  # Modify these values

# Add new equipment
TABLET_PRESSES = ["PRESS-A", "PRESS-B", "PRESS-C", "PRESS-D"]  # Add new press

# Modify process parameters
compression_force_mean = 15.0  # Change from 12.0 to 15.0 kN
compression_force_std = 1.0    # Adjust variability
```

---

### 2. `generate_qc_data.py`
**Purpose:** Generates QC laboratory testing results with full Critical Quality Attributes (CQAs)

**Data Generated:**
- 86 columns per batch
- Complete analytical testing suite
- USP/EP compliant test methods

**Key Features:**
| Test Category | Details |
|---------------|---------|
| Identification | IR spectroscopy, HPLC retention time |
| Assay | HPLC with 6 injections, SST parameters (%RSD, tailing, plates) |
| Dissolution | 6-vessel testing at 15, 30, 45 min + individual results |
| Content Uniformity | 10-unit testing with AV calculation |
| Impurities | Impurity A, B, C, unknown, total (HPLC) |
| Physical | Appearance, hardness, friability, disintegration, weight |
| Microbial | TAMC, TYMC, E. coli, Salmonella, S. aureus |

**Hidden Scenarios Embedded:**
- 2022: Dissolution variability (June) from excipient issue
- 2023: Assay method bias (Q2) from lab transition
- 2025: Higher impurities (Nov) from new API supplier

**Customization:**
```python
# Change specification limits
ASSAY_SPEC = {"min": 95.0, "max": 105.0}  # Currently 95-105%
DISSOLUTION_SPEC = {"Q": 80}              # Q value for dissolution

# Add new test
"new_test_result": round(np.random.normal(target, std), 2),

# Modify impurity profile
impurity_a_mean = 0.08  # Change from 0.05 to 0.08%
```

---

### 3. `generate_stability_data.py`
**Purpose:** Generates ICH-compliant stability study data

**Data Generated:**
- 30 columns per stability pull
- Long-term, Accelerated, and Intermediate conditions
- 5% of batches enrolled in stability

**Key Features:**
| Condition | Temperature | Humidity | Duration | Pull Points |
|-----------|-------------|----------|----------|-------------|
| Long-term | 25°C | 60% RH | 36 months | 0, 3, 6, 9, 12, 18, 24, 36 mo |
| Accelerated | 40°C | 75% RH | 6 months | 0, 1, 2, 3, 6 mo |
| Intermediate | 30°C | 65% RH | 12 months | 0, 3, 6, 9, 12 mo |

**Tests at Each Pull:**
- Assay (with degradation simulation)
- Dissolution
- Impurities (with accumulation)
- Water content
- Hardness, Appearance

**Customization:**
```python
# Change enrollment rate
enrollment_rate = 0.10  # 10% instead of 5%

# Modify degradation kinetics
degradation_rate = 0.002  # Faster degradation per month

# Add new stability condition
CONDITIONS["Photostability"] = {
    "temp": 25, "rh": 60, "light": "ICH Option 2",
    "duration_months": 3, "pull_points": [0, 1, 2, 3]
}
```

---

### 4. `generate_environmental_data.py`
**Purpose:** Generates clean room environmental monitoring data

**Data Generated:**
- 30 columns per monitoring record
- Daily monitoring across 10 rooms
- ~18,500 records per year

**Key Features:**
| Room | Classification | Monitoring |
|------|----------------|------------|
| GR-101 | ISO 8 | Granulation |
| DR-101 | ISO 8 | Drying |
| BL-101 | ISO 8 | Blending |
| CP-101, CP-102 | ISO 7 | Compression |
| PK-101 | ISO 8 | Packaging |
| WH-101, WH-102 | Controlled | Warehouse |
| QC-LAB | Controlled | QC Laboratory |
| MICRO-LAB | ISO 7 | Microbiology Lab |

**Parameters Monitored:**
- Particle counts (0.5µm, 5.0µm)
- Viable monitoring (settle plates, contact plates, air samples)
- Temperature, Humidity, Differential pressure

**Customization:**
```python
# Add new room
ROOMS["NEW-ROOM"] = {
    "name": "New Process Area",
    "classification": "ISO 7",
    "temp_range": (18, 22),
    "rh_range": (35, 55),
    "dp_range": (15, 30)
}

# Change monitoring frequency
monitoring_frequency = "twice_daily"  # Instead of daily
```

---

### 5. `generate_complaints_data.py`
**Purpose:** Generates customer complaints and market feedback

**Data Generated:**
- 26 columns per complaint
- 40-70 complaints per year
- Linked to specific batches

**Key Features:**
| Category | Examples |
|----------|----------|
| Product Quality | Broken tablets, discoloration, foreign particles |
| Efficacy | Not effective, delayed onset |
| Adverse Event | Allergic reaction, GI upset, rash |
| Labeling | Missing expiry, illegible lot |

**Data Includes:**
- Severity classification (Critical/Major/Minor)
- Investigation tracking
- Root cause analysis
- Regulatory reporting status
- CAPA linkage

**Customization:**
```python
# Add new complaint category
COMPLAINT_CATEGORIES["Packaging"] = [
    "Damaged box",
    "Missing desiccant",
    "Torn label"
]

# Change complaint rate
complaint_rate = 0.02  # 2% of batches instead of 0.5-1%

# Add new markets
MARKETS.append("Singapore")
```

---

### 6. `generate_capa_data.py`
**Purpose:** Generates Corrective and Preventive Action records

**Data Generated:**
- 38 columns per CAPA
- 80-140 CAPAs per year
- Linked to deviations, complaints, audits

**Key Features:**
| Source | Percentage |
|--------|------------|
| Deviation | 35% |
| Customer Complaint | 20% |
| OOS Investigation | 15% |
| Internal Audit | 10% |
| External Audit | 5% |
| Other | 15% |

**Data Includes:**
- Risk assessment (probability × severity)
- Root cause analysis method (5-Why, Fishbone, FMEA)
- Action tracking with timelines
- Effectiveness verification
- Extension tracking

**Customization:**
```python
# Add new root cause category
ROOT_CAUSE_CATEGORIES.append("Software bug")

# Change CAPA target timelines
target_days = {"Critical": 21, "High": 45, ...}  # Faster closure

# Add new RCA method
rca_methods = ["5-Why", "Fishbone", "Kepner-Tregoe", "Apollo"]
```

---

### 7. `generate_raw_materials_data.py`
**Purpose:** Generates raw material receipts and supplier performance

**Data Generated:**
- 46 columns per receipt (700-730 per year)
- 28 columns per supplier (7-8 suppliers)
- Complete incoming inspection data

**Key Features:**

**Materials Tracked:**
| Code | Material | Category |
|------|----------|----------|
| RM-API-001 | Paracetamol API | Active Ingredient |
| RM-EXC-001 | MCC PH-102 | Diluent/Binder |
| RM-EXC-002 | PVP K30 | Binder |
| RM-EXC-003 | Croscarmellose Sodium | Disintegrant |
| RM-EXC-004 | Magnesium Stearate | Lubricant |
| RM-EXC-005 | Colloidal Silicon Dioxide | Glidant |
| PM-PRI-001 | HDPE Bottle | Primary Packaging |
| PM-SEC-001 | Carton Box | Secondary Packaging |

**Supplier Performance Metrics:**
- On-time delivery rate
- Quality acceptance rate
- Audit scores
- CAPA count

**Hidden Scenarios:**
- 2022: SUP-003 (MCC supplier) quality issues
- 2025: SUP-008 (new API supplier) introduced in November

**Customization:**
```python
# Add new material
MATERIALS["RM-NEW-001"] = {
    "name": "New Excipient",
    "category": "Excipient - Coating",
    "unit": "kg",
    "spec": "USP-NF",
    "storage": "Controlled Room Temperature",
    "retest_months": 24
}

# Add new supplier
SUPPLIERS["SUP-009"] = {
    "name": "NewChem Inc",
    "country": "USA",
    "materials": ["RM-NEW-001"],
    "tier": "Approved"
}
```

---

### 8. `generate_equipment_data.py`
**Purpose:** Generates equipment calibration and maintenance records

**Data Generated:**
- 27 columns per calibration (168 per year)
- 23 columns per PM (85 per year)
- Covers 24 equipment items

**Key Features:**

**Equipment Categories:**
| Type | Examples | Calibration Frequency |
|------|----------|----------------------|
| Tablet Press | PRESS-A, B, C | Every 3 months |
| Granulator | GR-001, GR-002 | Every 6 months |
| Dryer | DR-001, DR-002, DR-003 | Every 6 months |
| HPLC | HPLC-001, HPLC-002 | Annual |
| Dissolution | DISS-001, DISS-002 | Every 6 months |
| Balance | BAL-001, BAL-002, BAL-003 | Every 6 months |

**Calibration Data:**
- As-found vs as-left values
- Tolerance evaluation
- OOT tracking
- Impact assessment

**Hidden Scenarios:**
- 2021: Press-A force calibration failures (Sept-Nov)
- 2025: Press-B calibration drift (Aug)

**Customization:**
```python
# Add new equipment
EQUIPMENT["NEW-001"] = {
    "name": "New Analyzer",
    "type": "Analyzer",
    "location": "QC-LAB",
    "criticality": "High",
    "calibration_freq_months": 12,
    "pm_freq_months": 6,
    "parameters": ["Wavelength", "Resolution", "Noise"]
}

# Change calibration frequency
EQUIPMENT["PRESS-A"]["calibration_freq_months"] = 1  # Monthly
```

---

### 9. `generate_batch_release_data.py`
**Purpose:** Generates batch release and disposition records

**Data Generated:**
- 53 columns per batch
- Matches manufacturing batch count
- QP release decisions

**Key Features:**
| Element | Details |
|---------|---------|
| Review Checklist | 12-item checklist (batch record, IPC, QC, deviations, etc.) |
| Disposition | Released, On Hold, Rejected |
| Timelines | Review start, QC complete, release date |
| Linkages | Deviation, OOS, Change Control references |
| Market | Domestic, EU Export, US Export |

**Qualified Persons (QPs):**
- QP-001 through QP-005
- Rotation across batches

**Customization:**
```python
# Add new checklist item
RELEASE_CHECKLISTS.append("Artwork verification complete")

# Add new QP
QUALIFIED_PERSONS.append("QP-006")
QP_NAMES["QP-006"] = "Dr. New Person"

# Change release criteria
rejection_threshold = 0.05  # 5% base rejection rate
```

---

### 10. `generate_master_summary.py`
**Purpose:** Creates summary documentation and data index

**Output Generated:**
- `_data_index.csv` - File inventory with record counts
- `_hidden_scenarios.csv` - Scenario documentation
- `_apr_kpis.csv` - Key metrics by year
- `README.md` - Data documentation

---

## Generated Datasets

### Summary Statistics

| Dataset | Records | Columns | Size |
|---------|---------|---------|------|
| Manufacturing Extended | 43,299 | 60 | 15.8 MB |
| QC Lab Extended | 43,299 | 86 | 22.4 MB |
| Stability Data | 32,460 | 30 | 8.4 MB |
| Environmental Monitoring | 111,375 | 30 | 22.9 MB |
| Customer Complaints | 334 | 26 | 0.1 MB |
| CAPA Records | 682 | 38 | 0.3 MB |
| Raw Materials | 4,317 | 46 | 1.5 MB |
| Supplier Performance | 43 | 28 | 0.01 MB |
| Equipment Calibration | 1,008 | 27 | 0.2 MB |
| Preventive Maintenance | 510 | 23 | 0.1 MB |
| Batch Release | 43,299 | 53 | 14.7 MB |
| **TOTAL** | **561,252** | - | **~173 MB** |

### File Naming Convention

```
{dataset_type}_{year}.csv           # Single year (e.g., manufacturing_extended_2024.csv)
{dataset_type}_ALL.csv              # Combined all years (e.g., manufacturing_extended_ALL.csv)
```

---

## Hidden Scenarios

These scenarios are embedded in the data for AI detection and trend analysis:

| Year | Scenario | Detection Difficulty | Key Indicators |
|------|----------|---------------------|----------------|
| 2020 | COVID-19 Impact | Medium | Reduced Q2 production, higher variability |
| 2021 | Press-A Degradation | Medium-Hard | Hardness drift Sept-Nov, calibration failures |
| 2022 | Excipient Supplier Issue | Medium | June dissolution variability, MCC rejections |
| 2023 | Lab Method Transition | Hard | Q2 assay positive bias, higher SST %RSD |
| 2024 | Seasonal Temperature | Easy-Medium | July-Aug higher drying temps |
| 2025 | Press-B + New Supplier | Medium | Aug force drift, Nov impurity increase |
| All | Missed Deviations | Medium | ~20/year low yield without deviation |

---

## Customization Guide

### Adding a New Product

1. **Create new batch ID format:**
```python
PRODUCT_CODE = "IBUP-400-TAB"
BATCH_FORMAT = f"IBUP-{year_short}-{batch_num:04d}"
```

2. **Modify specifications:**
```python
SPECS = {
    "assay_min": 90.0,
    "assay_max": 110.0,
    "dissolution_q": 75,
    "hardness_min": 6.0,
    "hardness_max": 12.0
}
```

3. **Update manufacturing parameters:**
```python
BATCH_SIZE_KG = 150  # Different batch size
TABLET_WEIGHT_MG = 450  # Different tablet weight
```

### Changing Time Period

```python
# In each script, modify:
YEARS = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]  # Extended range
```

### Adding New Hidden Scenarios

```python
# In generate_comprehensive_apr_data.py or relevant script:

# Example: Adding a cleaning validation issue
if year == 2024 and month == 3:
    if random.random() > 0.8:
        # Simulate cleaning residue issue
        api_weight *= 1.002  # Slightly elevated API
        comments = "Potential cleaning residue"
```

### Modifying Statistical Distributions

```python
# Change from normal to other distributions:
# Normal (current)
value = np.random.normal(mean, std)

# Uniform
value = np.random.uniform(low, high)

# Log-normal (for skewed data)
value = np.random.lognormal(mean, sigma)

# Add outliers
if random.random() < 0.01:  # 1% outlier rate
    value = value * random.choice([0.8, 1.2])  # ±20% outlier
```

### Linking New Data Sources

```python
# Example: Link complaints to specific QC results
qc_file = f"{OUTPUT_DIR}qc_lab_extended_{year}.csv"
qc_df = pd.read_csv(qc_file)

# Find batches with borderline dissolution
borderline_batches = qc_df[qc_df["dissolution_avg"] < 85]["batch_id"].tolist()

# Generate complaints preferentially for these batches
if batch_id in borderline_batches:
    complaint_probability *= 2  # Double complaint rate
```

---

## Usage Examples

### Load Data for Analysis
```python
import pandas as pd

# Load single year
mfg_2024 = pd.read_csv('apr_data/manufacturing_extended_2024.csv')
qc_2024 = pd.read_csv('apr_data/qc_lab_extended_2024.csv')

# Load all years
mfg_all = pd.read_csv('apr_data/manufacturing_extended_ALL.csv')

# Merge manufacturing and QC
merged = pd.merge(mfg_2024, qc_2024, on='batch_id')
```

### Trend Analysis
```python
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('apr_data/qc_lab_extended_ALL.csv')

# Monthly trend
df['month'] = pd.to_datetime(df['testing_date']).dt.to_period('M')
monthly_assay = df.groupby('month')['assay_mean'].mean()

# Plot
monthly_assay.plot(figsize=(12, 6), title='Assay Trend 2020-2025')
plt.ylabel('Assay (%)')
plt.show()
```

### Anomaly Detection
```python
# Find batches with low yield but no deviation
df = pd.read_csv('apr_data/batch_release_ALL.csv')

anomalies = df[
    (df['actual_yield_pct'] < 95) & 
    (df['has_deviation'] == 'No') &
    (df['disposition'] == 'Released')
]

print(f"Found {len(anomalies)} potentially missed deviations")
```

### Supplier Analysis
```python
# Analyze supplier quality trends
rm = pd.read_csv('apr_data/raw_materials_ALL.csv')

# Rejection rate by supplier
rejection_by_supplier = rm.groupby('supplier_id').agg({
    'grn_number': 'count',
    'test_status': lambda x: (x == 'Fail').sum()
}).rename(columns={'grn_number': 'total', 'test_status': 'rejections'})

rejection_by_supplier['rejection_rate'] = (
    rejection_by_supplier['rejections'] / rejection_by_supplier['total'] * 100
)
```

---

## Technical Reference

### Product Specifications

| Parameter | Specification | Test Method |
|-----------|--------------|-------------|
| Assay | 95.0 - 105.0% | HPLC (USP) |
| Dissolution (30 min) | NLT 80% (Q) | USP <711> Apparatus II |
| Content Uniformity | AV ≤ 15.0 | USP <905> |
| Total Impurities | NMT 0.5% | HPLC |
| Individual Unknown Impurity | NMT 0.10% | HPLC |
| Hardness | 8 - 14 kp | USP <1217> |
| Friability | NMT 1.0% | USP <1216> |
| Disintegration | NMT 15 min | USP <701> |
| Water Content | NMT 4.0% | USP <921> Method I |
| TAMC | NMT 1000 CFU/g | USP <61> |
| TYMC | NMT 100 CFU/g | USP <61> |

### Equipment IDs

| ID | Equipment | Location |
|----|-----------|----------|
| GR-001, GR-002 | High Shear Granulator HSG-500 | GR-101 |
| DR-001, DR-002 | Fluid Bed Dryer FBD-200 | DR-101 |
| DR-003 | Tray Dryer TD-100 | DR-101 |
| ML-001 | Oscillating Granulator OG-200 | ML-101 |
| BL-001 | V-Blender VB-500 | BL-101 |
| BL-002 | Double Cone Blender DCB-500 | BL-101 |
| PRESS-A, PRESS-B | Rotary Tablet Press RTP-45 | CP-101 |
| PRESS-C | Rotary Tablet Press RTP-45 | CP-102 |
| HPLC-001, HPLC-002 | HPLC Systems | QC-LAB |
| DISS-001, DISS-002 | Dissolution Apparatus | QC-LAB |

### Regulatory References

- **ICH Q1A(R2)** - Stability Testing of New Drug Substances and Products
- **ICH Q2(R1)** - Validation of Analytical Procedures
- **ICH Q3A/B** - Impurities in New Drug Substances/Products
- **ICH Q7** - Good Manufacturing Practice for APIs
- **ICH Q9** - Quality Risk Management
- **ICH Q10** - Pharmaceutical Quality System
- **ISO 14644** - Cleanrooms and Associated Controlled Environments
- **USP <1> - <1000>** - General Chapters

---

## Support

For questions or issues with data generation:
1. Check the script docstrings for detailed parameter documentation
2. Review the `_hidden_scenarios.csv` file for embedded scenario details
3. Examine the `_data_index.csv` for dataset statistics

---

**Version:** 1.0  
**Last Updated:** January 2026  
**Product:** Paracetamol 500mg Tablets (PARA-500-TAB)  
**Data Period:** 2020-2025
