"""
Data Analysis Script for Credit Scoring System
Performs exploratory data analysis on all datasets
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings

warnings.filterwarnings('ignore')

# Set paths
DATA_RAW = Path('data/raw')
REPORTS = Path('reports')

def analyze_dataset(filepath, name):
    """Analyze a single dataset and return summary statistics"""
    try:
        df = pd.read_csv(filepath)

        # Basic info
        rows, cols = df.shape

        # Missing data
        missing_count = df.isnull().sum().sum()
        total_cells = rows * cols
        missing_pct = round((missing_count / total_cells) * 100, 2) if total_cells > 0 else 0

        # Data types
        numeric_cols = len(df.select_dtypes(include=[np.number]).columns)
        categorical_cols = len(df.select_dtypes(include=['object']).columns)

        # Memory usage
        memory_mb = round(df.memory_usage(deep=True).sum() / 1024**2, 2)

        return {
            'Dataset': name,
            'Rows': rows,
            'Columns': cols,
            'Numeric_Features': numeric_cols,
            'Categorical_Features': categorical_cols,
            'Missing_Data_Pct': missing_pct,
            'Memory_MB': memory_mb,
            'Column_Names': ', '.join(df.columns[:10].tolist()) + ('...' if cols > 10 else '')
        }
    except Exception as e:
        print(f"Error analyzing {name}: {e}")
        return None

def analyze_rural_credit():
    """Detailed analysis of Rural Credit dataset"""
    df = pd.read_csv(DATA_RAW / 'RuralCreditData.csv')

    print("\n" + "="*80)
    print("RURAL CREDIT DATA ANALYSIS")
    print("="*80)
    print(f"\nShape: {df.shape}")
    print(f"\nColumns: {df.columns.tolist()}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nSummary Statistics:\n{df.describe()}")
    print(f"\nMissing Values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")

    # Categorical analysis
    for col in df.select_dtypes(include=['object']).columns[:5]:
        print(f"\n{col} - Value Counts:")
        print(df[col].value_counts().head())

    return df

def analyze_farmers():
    """Detailed analysis of Farmers dataset"""
    df = pd.read_csv(DATA_RAW / 'farmers_salary_transactions.csv')

    print("\n" + "="*80)
    print("FARMERS MICROFINANCE DATA ANALYSIS")
    print("="*80)
    print(f"\nShape: {df.shape}")
    print(f"\nColumns: {df.columns.tolist()}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nSummary Statistics:\n{df.describe()}")
    print(f"\nMissing Values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")

    return df

def analyze_electricity():
    """Detailed analysis of Electricity Bills dataset"""
    df = pd.read_csv(DATA_RAW / 'electricity_bill_dataset.csv')

    print("\n" + "="*80)
    print("ELECTRICITY BILL DATA ANALYSIS")
    print("="*80)
    print(f"\nShape: {df.shape}")
    print(f"\nColumns: {df.columns.tolist()}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nSummary Statistics:\n{df.describe()}")
    print(f"\nMissing Values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")

    return df

def main():
    """Main execution function"""
    print("Starting Data Analysis...")

    # Create reports directory if it doesn't exist
    REPORTS.mkdir(exist_ok=True)

    # Analyze all datasets
    datasets = [
        (DATA_RAW / 'RuralCreditData.csv', 'Rural Credit Data'),
        (DATA_RAW / 'farmers_salary_transactions.csv', 'Farmers Microfinance'),
        (DATA_RAW / 'electricity_bill_dataset.csv', 'Electricity Bills'),
    ]

    summaries = []
    for filepath, name in datasets:
        if filepath.exists():
            summary = analyze_dataset(filepath, name)
            if summary:
                summaries.append(summary)
        else:
            print(f"Warning: {filepath} not found")

    # Create summary DataFrame
    summary_df = pd.DataFrame(summaries)

    # Save summary
    summary_path = REPORTS / 'data_summary.csv'
    summary_df.to_csv(summary_path, index=False)
    print(f"\n\nSummary saved to: {summary_path}")

    print("\n" + "="*80)
    print("DATASET COMPARISON")
    print("="*80)
    print(summary_df.to_string(index=False))

    # Detailed analysis
    print("\n\nPerforming detailed analysis...")
    df_rural = analyze_rural_credit()
    df_farmers = analyze_farmers()
    df_electricity = analyze_electricity()

    # Key insights
    print("\n" + "="*80)
    print("KEY INSIGHTS")
    print("="*80)

    print("\n1. RURAL CREDIT DATA:")
    print(f"   - Total records: {len(df_rural):,}")
    print(f"   - Features available: {len(df_rural.columns)}")

    print("\n2. FARMERS MICROFINANCE:")
    print(f"   - Total transactions: {len(df_farmers):,}")
    print(f"   - Features available: {len(df_farmers.columns)}")

    print("\n3. ELECTRICITY BILLS:")
    print(f"   - Total households: {len(df_electricity):,}")
    print(f"   - Features available: {len(df_electricity.columns)}")

    print("\n\nAnalysis complete!")

if __name__ == "__main__":
    main()
