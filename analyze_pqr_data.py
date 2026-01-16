"""
PQR Data Analyzer
Analyzes the real PQR Document Alpha 1000.xls to understand data structure and statistics.
This serves as the basis for generating realistic synthetic pharmaceutical data.
"""

import pandas as pd
import numpy as np
import json
from pathlib import Path

def load_pqr_data(filepath: str = "PQR Document Alpha 1000.xls"):
    """Load and parse the PQR Excel file."""
    xls = pd.ExcelFile(filepath)
    
    print("=" * 60)
    print("PQR DOCUMENT ANALYSIS - ALPHA 1000 mg TABLETS")
    print("=" * 60)
    print(f"\nSheets found: {xls.sheet_names}")
    
    return xls

def extract_manufacturing_data(xls) -> pd.DataFrame:
    """Extract manufacturing batch data from Résult2001 sheet."""
    df = pd.read_excel(xls, sheet_name='Résult2001', header=None)
    
    # Find header row (row 6 contains column names)
    header_row = 6
    df_clean = df.iloc[header_row:].reset_index(drop=True)
    df_clean.columns = df_clean.iloc[0]
    df_clean = df_clean.iloc[1:].reset_index(drop=True)
    
    # Select relevant columns
    columns_of_interest = [
        'LOT NUMBER', 'MNFG DATE', 'Masse moy', 'Dureté', 'Désag', 
        'LOD', 'pH', 'ASSAY', 'Dissol %', 'Total gran', 'Rdt mél',
        'Masse comp', 'Nb comp', 'Rdt COMP %', 'Comp pell', 
        'Rdt Pell %', 'Rdt final', 'Rdt final %'
    ]
    
    # Filter to available columns
    available_cols = [c for c in columns_of_interest if c in df_clean.columns]
    df_mfg = df_clean[available_cols].copy()
    
    # Clean up lot numbers (remove rows without valid lot numbers)
    df_mfg = df_mfg[df_mfg['LOT NUMBER'].notna()]
    df_mfg = df_mfg[df_mfg['LOT NUMBER'].astype(str).str.match(r'^4[A-Z]\d{3}', na=False)]
    
    return df_mfg

def extract_statistical_data(xls) -> dict:
    """Extract statistical process control data from Stat2001 sheet."""
    df = pd.read_excel(xls, sheet_name='Stat2001', header=None)
    
    sections = {}
    current_section = None
    section_data = []
    
    for i, row in df.iterrows():
        val = str(row[0]) if pd.notna(row[0]) else ''
        
        # Detect section headers
        if val in ['Dosage', 'PH', 'Teneur en eau', 'DIssolution', 
                   'Rdt mélange', 'Rdt COMP %', 'Rdt Pell %', 'Rdt FINAL']:
            if current_section and section_data:
                sections[current_section] = pd.DataFrame(section_data)
            current_section = val
            section_data = []
            continue
        
        # Skip header row (N°Lot)
        if val == 'N°Lot':
            continue
            
        # Collect data rows (lot numbers start with 4)
        if val.startswith('4') and len(val) >= 5:
            section_data.append({
                'Lot': row[0],
                'Value': row[1],
                'MR': row[2],
                'MRbar': row[3],
                'Mean': row[4],
                'UCL': row[5],
                'LCL': row[6],
                'LWL': row[7],
                'UWL': row[8]
            })
    
    # Don't forget the last section
    if current_section and section_data:
        sections[current_section] = pd.DataFrame(section_data)
    
    return sections

def calculate_statistics(df_mfg: pd.DataFrame) -> dict:
    """Calculate statistics for key parameters."""
    stats = {}
    
    numeric_columns = {
        'Masse moy': 'Average Mass (g)',
        'Dureté': 'Hardness (N)',
        'Désag': 'Disintegration (min)',
        'LOD': 'Loss on Drying (%)',
        'pH': 'pH',
        'ASSAY': 'Assay (mg)',
        'Dissol %': 'Dissolution (%)',
        'Total gran': 'Total Granulation (%)',
        'Rdt mél': 'Mixing Yield (%)',
        'Rdt COMP %': 'Compression Yield (%)',
        'Rdt Pell %': 'Coating Yield (%)',
        'Rdt final %': 'Final Yield (%)'
    }
    
    for col, description in numeric_columns.items():
        if col in df_mfg.columns:
            values = pd.to_numeric(df_mfg[col], errors='coerce').dropna()
            if len(values) > 0:
                stats[col] = {
                    'description': description,
                    'count': int(len(values)),
                    'mean': float(values.mean()),
                    'std': float(values.std()),
                    'min': float(values.min()),
                    'max': float(values.max()),
                    'median': float(values.median()),
                    'q25': float(values.quantile(0.25)),
                    'q75': float(values.quantile(0.75))
                }
    
    return stats

def analyze_lot_patterns(df_mfg: pd.DataFrame) -> dict:
    """Analyze lot number patterns."""
    lots = df_mfg['LOT NUMBER'].astype(str).tolist()
    
    # Extract patterns: 4E013, 4E014, etc.
    prefixes = [lot[:2] for lot in lots if len(lot) >= 2]
    prefix_counts = pd.Series(prefixes).value_counts().to_dict()
    
    return {
        'total_lots': len(lots),
        'prefix_distribution': prefix_counts,
        'lot_examples': lots[:10]
    }

def generate_analysis_report(xls):
    """Generate a complete analysis report."""
    print("\n" + "=" * 60)
    print("EXTRACTING MANUFACTURING DATA")
    print("=" * 60)
    
    df_mfg = extract_manufacturing_data(xls)
    print(f"\nExtracted {len(df_mfg)} batch records")
    
    # Handle mixed date types
    try:
        dates = pd.to_datetime(df_mfg['MNFG DATE'], errors='coerce')
        valid_dates = dates.dropna()
        if len(valid_dates) > 0:
            print(f"Date range: {valid_dates.min()} to {valid_dates.max()}")
        else:
            print("Date range: Unable to parse dates")
    except:
        print("Date range: Mixed date formats in data")
    
    print("\n" + "=" * 60)
    print("PARAMETER STATISTICS")
    print("=" * 60)
    
    stats = calculate_statistics(df_mfg)
    for param, values in stats.items():
        print(f"\n{values['description']} ({param}):")
        print(f"  Count: {values['count']}")
        print(f"  Mean: {values['mean']:.3f} ± {values['std']:.3f}")
        print(f"  Range: [{values['min']:.3f}, {values['max']:.3f}]")
        print(f"  Median: {values['median']:.3f}")
    
    print("\n" + "=" * 60)
    print("LOT NUMBER PATTERNS")
    print("=" * 60)
    
    lot_patterns = analyze_lot_patterns(df_mfg)
    print(f"\nTotal lots: {lot_patterns['total_lots']}")
    print(f"Prefix distribution: {lot_patterns['prefix_distribution']}")
    print(f"Example lots: {lot_patterns['lot_examples']}")
    
    print("\n" + "=" * 60)
    print("STATISTICAL PROCESS CONTROL DATA")
    print("=" * 60)
    
    spc_sections = extract_statistical_data(xls)
    for section_name, section_df in spc_sections.items():
        print(f"\n{section_name}: {len(section_df)} data points")
        if 'Value' in section_df.columns:
            values = pd.to_numeric(section_df['Value'], errors='coerce').dropna()
            if len(values) > 0:
                print(f"  Mean: {values.mean():.3f}, Std: {values.std():.3f}")
    
    return df_mfg, stats, lot_patterns, spc_sections

def export_clean_data(df_mfg: pd.DataFrame, stats: dict, output_dir: str = "real_data"):
    """Export cleaned data and statistics."""
    Path(output_dir).mkdir(exist_ok=True)
    
    # Export manufacturing data
    df_mfg.to_csv(f"{output_dir}/manufacturing_batches.csv", index=False)
    print(f"\nExported manufacturing data to {output_dir}/manufacturing_batches.csv")
    
    # Export statistics
    with open(f"{output_dir}/parameter_statistics.json", 'w') as f:
        json.dump(stats, f, indent=2)
    print(f"Exported statistics to {output_dir}/parameter_statistics.json")
    
    return True

if __name__ == "__main__":
    # Load and analyze the PQR data
    xls = load_pqr_data()
    
    # Generate comprehensive analysis
    df_mfg, stats, lot_patterns, spc_sections = generate_analysis_report(xls)
    
    # Export clean data
    export_clean_data(df_mfg, stats)
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("=" * 60)
    print("\nThe real PQR data has been analyzed and exported.")
    print("Use the statistics to generate realistic synthetic data.")
