"""
Data Cleaning Module for Credit Scoring System
Handles cleaning and preprocessing of all datasets
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
import logging

warnings.filterwarnings('ignore')

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Paths
DATA_RAW = Path('data/raw')
DATA_PROCESSED = Path('data/processed')

class RuralCreditCleaner:
    """Clean and preprocess Rural Credit dataset"""

    def __init__(self, input_path):
        self.input_path = input_path
        self.df = None

    def load_data(self):
        """Load raw data"""
        logger.info(f"Loading data from {self.input_path}")
        self.df = pd.read_csv(self.input_path)
        logger.info(f"Loaded {len(self.df)} records with {len(self.df.columns)} columns")
        return self

    def clean_age(self):
        """Clean age outliers - remove unrealistic ages"""
        logger.info("Cleaning age column...")
        original_count = len(self.df)

        # Remove ages outside reasonable range (18-100 years for loan eligibility)
        self.df = self.df[(self.df['age'] >= 18) & (self.df['age'] <= 100)]

        removed = original_count - len(self.df)
        logger.info(f"Removed {removed} records with invalid ages (kept {len(self.df)} records)")
        return self

    def standardize_city_names(self):
        """Standardize city name formats"""
        logger.info("Standardizing city names...")
        if 'city' in self.df.columns:
            # Convert to title case and strip whitespace
            self.df['city'] = self.df['city'].str.strip().str.title()
            logger.info(f"Standardized {self.df['city'].nunique()} unique city names")
        return self

    def handle_missing_values(self):
        """Handle missing values with appropriate imputation"""
        logger.info("Handling missing values...")

        # Categorical columns - fill with 'Unknown'
        categorical_cols = ['city', 'social_class', 'type_of_house', 'secondary_business', 'loan_purpose']
        for col in categorical_cols:
            if col in self.df.columns:
                missing_count = self.df[col].isnull().sum()
                if missing_count > 0:
                    self.df[col].fillna('Unknown', inplace=True)
                    logger.info(f"  - {col}: Filled {missing_count} missing values with 'Unknown'")

        # Numerical columns - fill with median
        numerical_cols = ['monthly_expenses', 'home_ownership', 'house_area',
                         'sanitary_availability', 'water_availabity']
        for col in numerical_cols:
            if col in self.df.columns:
                missing_count = self.df[col].isnull().sum()
                if missing_count > 0:
                    median_value = self.df[col].median()
                    self.df[col].fillna(median_value, inplace=True)
                    logger.info(f"  - {col}: Filled {missing_count} missing values with median ({median_value:.2f})")

        return self

    def clean_income_expenses(self):
        """Clean income and expense outliers"""
        logger.info("Cleaning income and expense outliers...")

        # Remove negative values
        if 'annual_income' in self.df.columns:
            original_count = len(self.df)
            self.df = self.df[self.df['annual_income'] >= 0]
            removed = original_count - len(self.df)
            if removed > 0:
                logger.info(f"  - Removed {removed} records with negative income")

        if 'monthly_expenses' in self.df.columns:
            self.df = self.df[self.df['monthly_expenses'] >= 0]

        # Cap extreme outliers using IQR method
        for col in ['annual_income', 'monthly_expenses']:
            if col in self.df.columns:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                upper_bound = Q3 + 3 * IQR  # 3*IQR for extreme outliers

                outliers = (self.df[col] > upper_bound).sum()
                if outliers > 0:
                    self.df.loc[self.df[col] > upper_bound, col] = upper_bound
                    logger.info(f"  - {col}: Capped {outliers} extreme outliers at {upper_bound:.2f}")

        return self

    def clean_loan_data(self):
        """Clean loan-related columns"""
        logger.info("Cleaning loan data...")

        # Remove records with zero or negative loan amounts
        if 'loan_amount' in self.df.columns:
            original_count = len(self.df)
            self.df = self.df[self.df['loan_amount'] > 0]
            removed = original_count - len(self.df)
            if removed > 0:
                logger.info(f"  - Removed {removed} records with invalid loan amounts")

        # Ensure loan installments are positive
        if 'loan_installments' in self.df.columns:
            self.df = self.df[self.df['loan_installments'] >= 0]

        return self

    def add_derived_features(self):
        """Add derived features for better analysis"""
        logger.info("Adding derived features...")

        # Income to expense ratio
        if 'annual_income' in self.df.columns and 'monthly_expenses' in self.df.columns:
            self.df['monthly_income'] = self.df['annual_income'] / 12
            self.df['income_expense_ratio'] = self.df['monthly_income'] / (self.df['monthly_expenses'] + 1)
            logger.info("  - Added income_expense_ratio")

        # Total dependents
        if 'old_dependents' in self.df.columns and 'young_dependents' in self.df.columns:
            self.df['total_dependents'] = self.df['old_dependents'] + self.df['young_dependents']
            self.df['dependency_ratio'] = self.df['total_dependents'] / (self.df['occupants_count'] + 1)
            logger.info("  - Added total_dependents and dependency_ratio")

        # Loan to income ratio
        if 'loan_amount' in self.df.columns and 'annual_income' in self.df.columns:
            self.df['loan_to_income_ratio'] = self.df['loan_amount'] / (self.df['annual_income'] + 1)
            logger.info("  - Added loan_to_income_ratio")

        # EMI to monthly income ratio
        if 'loan_amount' in self.df.columns and 'loan_installments' in self.df.columns:
            self.df['estimated_emi'] = self.df['loan_amount'] / (self.df['loan_installments'] + 1)
            if 'monthly_income' in self.df.columns:
                self.df['emi_to_income_ratio'] = self.df['estimated_emi'] / (self.df['monthly_income'] + 1)
                logger.info("  - Added emi_to_income_ratio")

        # Has secondary business indicator
        if 'secondary_business' in self.df.columns:
            self.df['has_secondary_income'] = (self.df['secondary_business'] != 'none') & \
                                               (self.df['secondary_business'] != 'Unknown')
            self.df['has_secondary_income'] = self.df['has_secondary_income'].astype(int)
            logger.info("  - Added has_secondary_income indicator")

        return self

    def save_cleaned_data(self, output_path):
        """Save cleaned data to processed folder"""
        logger.info(f"Saving cleaned data to {output_path}")
        DATA_PROCESSED.mkdir(exist_ok=True)
        self.df.to_csv(output_path, index=False)
        logger.info(f"Saved {len(self.df)} cleaned records")
        return self

    def get_cleaning_summary(self):
        """Generate summary of cleaning operations"""
        summary = {
            'total_records': len(self.df),
            'total_features': len(self.df.columns),
            'missing_values': self.df.isnull().sum().sum(),
            'memory_mb': round(self.df.memory_usage(deep=True).sum() / 1024**2, 2)
        }
        return summary


class FarmersMicrofinanceCleaner:
    """Clean and preprocess Farmers Microfinance dataset"""

    def __init__(self, input_path):
        self.input_path = input_path
        self.df = None
        self.df_long = None

    def load_data(self):
        """Load raw data"""
        logger.info(f"Loading data from {self.input_path}")
        self.df = pd.read_csv(self.input_path)
        logger.info(f"Loaded {len(self.df)} farmers with {len(self.df.columns)} columns")
        return self

    def convert_to_long_format(self):
        """Convert wide format (52 week columns) to long format"""
        logger.info("Converting to long format...")

        # Identify week columns
        week_cols = [col for col in self.df.columns if col.startswith('Week')]

        # Melt to long format
        self.df_long = pd.melt(
            self.df,
            id_vars=['Farmer No.'],
            value_vars=week_cols,
            var_name='Week',
            value_name='Transaction'
        )

        # Extract week number
        self.df_long['Week_Number'] = self.df_long['Week'].str.extract('(\d+)').astype(int)

        logger.info(f"Created long format with {len(self.df_long)} records")
        return self

    def parse_transaction_data(self):
        """Parse transaction strings to extract amounts"""
        logger.info("Parsing transaction data...")

        # Try to extract numeric values from transaction strings
        # Assuming format might be like "Rs.1500" or "1500" etc.
        self.df_long['Transaction_Amount'] = pd.to_numeric(
            self.df_long['Transaction'].str.extract('(\d+\.?\d*)')[0],
            errors='coerce'
        )

        # Fill missing with 0
        self.df_long['Transaction_Amount'].fillna(0, inplace=True)

        logger.info(f"Parsed transaction amounts (avg: {self.df_long['Transaction_Amount'].mean():.2f})")
        return self

    def create_farmer_level_features(self):
        """Aggregate weekly data to create farmer-level features"""
        logger.info("Creating farmer-level features...")

        farmer_features = self.df_long.groupby('Farmer No.').agg({
            'Transaction_Amount': [
                'sum',      # Total annual income
                'mean',     # Average weekly income
                'std',      # Income volatility
                'min',      # Minimum week income
                'max',      # Maximum week income
                'count'     # Number of transactions
            ]
        })

        # Flatten column names
        farmer_features.columns = ['_'.join(col).strip() for col in farmer_features.columns.values]
        farmer_features.columns = [
            'total_annual_income', 'avg_weekly_income', 'income_volatility',
            'min_weekly_income', 'max_weekly_income', 'num_transactions'
        ]

        # Calculate coefficient of variation (volatility relative to mean)
        farmer_features['income_cv'] = farmer_features['income_volatility'] / \
                                       (farmer_features['avg_weekly_income'] + 1)

        # Income stability score (inverse of CV, normalized)
        farmer_features['income_stability_score'] = 1 / (1 + farmer_features['income_cv'])

        # Income growth trend (simple linear trend)
        income_trends = self.df_long.groupby('Farmer No.').apply(
            lambda x: np.polyfit(x['Week_Number'], x['Transaction_Amount'], 1)[0]
            if len(x) > 1 else 0
        )
        farmer_features['income_trend'] = income_trends

        logger.info(f"Created {len(farmer_features.columns)} farmer-level features")

        self.farmer_features = farmer_features.reset_index()
        return self

    def save_cleaned_data(self, output_path_long, output_path_features):
        """Save both long format and aggregated features"""
        logger.info("Saving cleaned data...")
        DATA_PROCESSED.mkdir(exist_ok=True)

        self.df_long.to_csv(output_path_long, index=False)
        logger.info(f"Saved long format to {output_path_long}")

        self.farmer_features.to_csv(output_path_features, index=False)
        logger.info(f"Saved farmer features to {output_path_features}")

        return self


class ElectricityBillCleaner:
    """Clean and preprocess Electricity Bills dataset"""

    def __init__(self, input_path):
        self.input_path = input_path
        self.df = None

    def load_data(self):
        """Load raw data"""
        logger.info(f"Loading data from {self.input_path}")
        self.df = pd.read_csv(self.input_path)
        logger.info(f"Loaded {len(self.df)} household records")
        return self

    def validate_data(self):
        """Validate data ranges"""
        logger.info("Validating data ranges...")

        # Remove any negative values in appliance counts and bills
        numeric_cols = ['Fan', 'Refrigerator', 'AirConditioner', 'Television',
                       'Monitor', 'MotorPump', 'MonthlyHours', 'ElectricityBill']

        original_count = len(self.df)
        for col in numeric_cols:
            if col in self.df.columns:
                self.df = self.df[self.df[col] >= 0]

        removed = original_count - len(self.df)
        if removed > 0:
            logger.info(f"  - Removed {removed} records with negative values")

        return self

    def create_wealth_index(self):
        """Create wealth index from appliance ownership"""
        logger.info("Creating wealth index...")

        # Weighted sum of appliances (higher weights for expensive items)
        weights = {
            'Fan': 1,
            'Refrigerator': 3,
            'AirConditioner': 5,
            'Television': 2,
            'Monitor': 3,
            'MotorPump': 2
        }

        self.df['appliance_wealth_score'] = 0
        for appliance, weight in weights.items():
            if appliance in self.df.columns:
                self.df['appliance_wealth_score'] += self.df[appliance] * weight

        # Normalize to 0-100 scale
        max_score = self.df['appliance_wealth_score'].max()
        if max_score > 0:
            self.df['appliance_wealth_index'] = (self.df['appliance_wealth_score'] / max_score) * 100

        logger.info(f"  - Mean wealth index: {self.df['appliance_wealth_index'].mean():.2f}")
        return self

    def categorize_income_levels(self):
        """Categorize households into income levels based on consumption"""
        logger.info("Categorizing income levels...")

        # Based on electricity bill amount
        if 'ElectricityBill' in self.df.columns:
            self.df['estimated_income_category'] = pd.cut(
                self.df['ElectricityBill'],
                bins=[0, 2000, 3500, 5000, float('inf')],
                labels=['Low', 'Lower-Middle', 'Middle', 'Upper-Middle']
            )

            logger.info(f"  - Income categories distribution:")
            logger.info(f"\n{self.df['estimated_income_category'].value_counts()}")

        return self

    def add_consumption_features(self):
        """Add derived consumption features"""
        logger.info("Adding consumption features...")

        # Total appliances
        appliance_cols = ['Fan', 'Refrigerator', 'AirConditioner', 'Television', 'Monitor', 'MotorPump']
        self.df['total_appliances'] = self.df[appliance_cols].sum(axis=1)

        # Consumption per appliance
        self.df['consumption_per_appliance'] = self.df['MonthlyHours'] / (self.df['total_appliances'] + 1)

        # Bill per hour
        self.df['cost_per_hour'] = self.df['ElectricityBill'] / (self.df['MonthlyHours'] + 1)

        logger.info(f"  - Added 3 consumption features")
        return self

    def save_cleaned_data(self, output_path):
        """Save cleaned data"""
        logger.info(f"Saving cleaned data to {output_path}")
        DATA_PROCESSED.mkdir(exist_ok=True)
        self.df.to_csv(output_path, index=False)
        logger.info(f"Saved {len(self.df)} cleaned records")
        return self


def main():
    """Main execution function"""
    logger.info("="*80)
    logger.info("STARTING DATA CLEANING PIPELINE")
    logger.info("="*80)

    # 1. Clean Rural Credit Data
    logger.info("\n1. CLEANING RURAL CREDIT DATA")
    logger.info("-"*80)
    rural_cleaner = RuralCreditCleaner(DATA_RAW / 'RuralCreditData.csv')
    rural_cleaner.load_data() \
                 .clean_age() \
                 .standardize_city_names() \
                 .handle_missing_values() \
                 .clean_income_expenses() \
                 .clean_loan_data() \
                 .add_derived_features() \
                 .save_cleaned_data(DATA_PROCESSED / 'rural_credit_cleaned.csv')

    rural_summary = rural_cleaner.get_cleaning_summary()
    logger.info(f"Rural Credit Summary: {rural_summary}")

    # 2. Clean Farmers Microfinance Data
    logger.info("\n2. CLEANING FARMERS MICROFINANCE DATA")
    logger.info("-"*80)
    farmers_cleaner = FarmersMicrofinanceCleaner(DATA_RAW / 'farmers_salary_transactions.csv')
    farmers_cleaner.load_data() \
                   .convert_to_long_format() \
                   .parse_transaction_data() \
                   .create_farmer_level_features() \
                   .save_cleaned_data(
                       DATA_PROCESSED / 'farmers_transactions_long.csv',
                       DATA_PROCESSED / 'farmers_features.csv'
                   )

    # 3. Clean Electricity Bills Data
    logger.info("\n3. CLEANING ELECTRICITY BILLS DATA")
    logger.info("-"*80)
    electricity_cleaner = ElectricityBillCleaner(DATA_RAW / 'electricity_bill_dataset.csv')
    electricity_cleaner.load_data() \
                       .validate_data() \
                       .create_wealth_index() \
                       .categorize_income_levels() \
                       .add_consumption_features() \
                       .save_cleaned_data(DATA_PROCESSED / 'electricity_bills_cleaned.csv')

    logger.info("\n" + "="*80)
    logger.info("DATA CLEANING PIPELINE COMPLETED")
    logger.info("="*80)
    logger.info("\nCleaned files saved to data/processed/:")
    logger.info("  - rural_credit_cleaned.csv")
    logger.info("  - farmers_transactions_long.csv")
    logger.info("  - farmers_features.csv")
    logger.info("  - electricity_bills_cleaned.csv")


if __name__ == "__main__":
    main()
