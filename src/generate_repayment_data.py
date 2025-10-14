"""
Synthetic Repayment Data Generator
Generates realistic repayment behavior based on risk segments and domain knowledge
"""

import pandas as pd
import numpy as np
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

DATA_PROCESSED = Path('data/processed')

class RepaymentDataGenerator:
    """Generate synthetic repayment data based on risk profiles"""

    def __init__(self, enriched_data_path):
        self.df = pd.read_csv(enriched_data_path)
        logger.info(f"Loaded {len(self.df)} beneficiary records")

    def generate_repayment_status(self):
        """Generate repayment status based on risk segment and credit readiness"""
        logger.info("Generating repayment status...")

        # Define default rates for each risk segment
        default_probabilities = {
            'Low Risk - High Need': 0.03,      # 3% default rate
            'Low Risk - Low Need': 0.05,       # 5% default rate
            'High Risk - High Need': 0.18,     # 18% default rate
            'High Risk - Low Need': 0.12,      # 12% default rate
        }

        # Adjust based on credit readiness score
        def calculate_default_prob(row):
            base_prob = default_probabilities.get(row['risk_segment'], 0.10)

            # Adjust based on credit readiness score (0-100)
            if 'credit_readiness_score' in row.index:
                score = row['credit_readiness_score']
                # Higher score = lower default probability
                adjustment = (70 - score) / 100 * 0.05  # Max ±5% adjustment
                final_prob = max(0.01, min(0.30, base_prob + adjustment))
            else:
                final_prob = base_prob

            # Additional adjustments
            if 'loan_to_income_ratio' in row.index and row['loan_to_income_ratio'] > 2:
                final_prob *= 1.3  # 30% higher risk if loan > 2x income

            if 'has_secondary_income' in row.index and row['has_secondary_income'] == 1:
                final_prob *= 0.85  # 15% lower risk with secondary income

            return final_prob

        # Calculate default probability for each beneficiary
        self.df['default_probability'] = self.df.apply(calculate_default_prob, axis=1)

        # Generate actual defaults based on probability
        np.random.seed(42)  # For reproducibility
        self.df['is_default'] = np.random.binomial(1, self.df['default_probability'])

        # Generate loan status
        def assign_loan_status(row):
            if row['is_default'] == 1:
                return np.random.choice(['Charged Off', 'Default'], p=[0.7, 0.3])
            else:
                return np.random.choice(['Fully Paid', 'Current'], p=[0.7, 0.3])

        self.df['loan_status'] = self.df.apply(assign_loan_status, axis=1)

        logger.info(f"  - Total defaults: {self.df['is_default'].sum()} ({self.df['is_default'].mean()*100:.2f}%)")
        logger.info(f"  - Loan status distribution:")
        logger.info(f"\n{self.df['loan_status'].value_counts()}")

        return self

    def generate_payment_history(self):
        """Generate payment history metrics"""
        logger.info("Generating payment history metrics...")

        # Days past due (DPD) - higher for defaulters
        self.df['days_past_due'] = np.where(
            self.df['is_default'] == 1,
            np.random.randint(30, 180, len(self.df)),  # 30-180 days for defaulters
            np.random.randint(0, 15, len(self.df))  # 0-15 days for non-defaulters
        )

        # Number of late payments
        self.df['num_late_payments'] = np.where(
            self.df['is_default'] == 1,
            np.random.randint(3, 10, len(self.df)),
            np.random.randint(0, 3, len(self.df))
        )

        # Payment completion rate (%)
        self.df['payment_completion_rate'] = np.where(
            self.df['is_default'] == 1,
            np.random.uniform(30, 70, len(self.df)),
            np.random.uniform(85, 100, len(self.df))
        )

        # Number of installments paid
        if 'loan_installments' in self.df.columns:
            self.df['installments_paid'] = (
                self.df['loan_installments'] * self.df['payment_completion_rate'] / 100
            ).astype(int)
        else:
            self.df['installments_paid'] = (
                np.random.randint(6, 24, len(self.df)) * self.df['payment_completion_rate'] / 100
            ).astype(int)

        logger.info("  - Payment history metrics generated")
        return self

    def generate_delinquency_features(self):
        """Generate delinquency-related features"""
        logger.info("Generating delinquency features...")

        # Delinquencies in past 2 years
        self.df['delinq_2yrs'] = np.where(
            self.df['is_default'] == 1,
            np.random.poisson(2, len(self.df)),
            np.random.poisson(0.3, len(self.df))
        )

        # Public records (bankruptcies, liens, etc.)
        self.df['public_records'] = np.where(
            self.df['is_default'] == 1,
            np.random.binomial(1, 0.15, len(self.df)),
            np.random.binomial(1, 0.02, len(self.df))
        )

        # Revolving credit utilization (as a proxy)
        self.df['revolving_utilization'] = np.where(
            self.df['is_default'] == 1,
            np.random.uniform(70, 100, len(self.df)),
            np.random.uniform(10, 50, len(self.df))
        )

        logger.info("  - Delinquency features generated")
        return self

    def generate_time_features(self):
        """Generate time-based features"""
        logger.info("Generating time features...")

        # Loan issue year (2018-2023)
        self.df['loan_issue_year'] = np.random.randint(2018, 2024, len(self.df))

        # Months since last payment
        self.df['months_since_last_payment'] = np.where(
            self.df['loan_status'].isin(['Charged Off', 'Default']),
            np.random.randint(6, 24, len(self.df)),
            np.random.randint(0, 2, len(self.df))
        )

        logger.info("  - Time features generated")
        return self

    def save_enriched_data(self, output_path):
        """Save data with repayment information"""
        logger.info(f"Saving enriched data with repayment info to {output_path}")
        self.df.to_csv(output_path, index=False)
        logger.info(f"  - Saved {len(self.df)} records with {len(self.df.columns)} features")
        return self

    def get_summary_stats(self):
        """Get summary statistics"""
        stats = {
            'Total Records': len(self.df),
            'Default Rate': f"{self.df['is_default'].mean() * 100:.2f}%",
            'Avg DPD (Defaulters)': f"{self.df[self.df['is_default']==1]['days_past_due'].mean():.1f} days",
            'Avg DPD (Non-Defaulters)': f"{self.df[self.df['is_default']==0]['days_past_due'].mean():.1f} days",
            'Avg Payment Rate (Defaulters)': f"{self.df[self.df['is_default']==1]['payment_completion_rate'].mean():.1f}%",
            'Avg Payment Rate (Non-Defaulters)': f"{self.df[self.df['is_default']==0]['payment_completion_rate'].mean():.1f}%",
        }
        return stats


def main():
    """Main execution function"""
    logger.info("="*80)
    logger.info("STARTING SYNTHETIC REPAYMENT DATA GENERATION")
    logger.info("="*80)

    # Load enriched data
    input_file = DATA_PROCESSED / 'rural_credit_enriched.csv'
    output_file = DATA_PROCESSED / 'rural_credit_with_repayment.csv'

    # Generate repayment data
    generator = RepaymentDataGenerator(input_file)
    generator.generate_repayment_status() \
             .generate_payment_history() \
             .generate_delinquency_features() \
             .generate_time_features() \
             .save_enriched_data(output_file)

    # Print summary
    logger.info("\n" + "="*80)
    logger.info("REPAYMENT DATA GENERATION COMPLETED")
    logger.info("="*80)
    logger.info("\nSummary Statistics:")
    stats = generator.get_summary_stats()
    for key, value in stats.items():
        logger.info(f"  - {key}: {value}")

    logger.info(f"\nDefault rate by risk segment:")
    default_by_segment = generator.df.groupby('risk_segment')['is_default'].agg(['count', 'sum', 'mean'])
    default_by_segment.columns = ['Total', 'Defaults', 'Default Rate']
    default_by_segment['Default Rate'] = (default_by_segment['Default Rate'] * 100).round(2).astype(str) + '%'
    logger.info(f"\n{default_by_segment}")


if __name__ == "__main__":
    main()
