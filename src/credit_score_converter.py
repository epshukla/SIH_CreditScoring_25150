"""
Credit Score Converter
Converts default probability (0-1) to FICO-style credit score (300-850)
"""

import numpy as np
import pandas as pd
import joblib
from pathlib import Path

class CreditScoreConverter:
    """
    Converts model prediction probabilities to credit scores (300-850)

    Score Ranges:
    - 300-579: Poor (High Default Risk)
    - 580-669: Fair (Medium-High Risk)
    - 670-739: Good (Medium Risk)
    - 740-799: Very Good (Low Risk)
    - 800-850: Exceptional (Very Low Risk)
    """

    def __init__(self):
        self.min_score = 300
        self.max_score = 850
        self.score_range = self.max_score - self.min_score

    def probability_to_score(self, default_probability):
        """
        Convert default probability to credit score

        Args:
            default_probability: float or array, probability of default (0-1)

        Returns:
            int or array: Credit score (300-850)
        """
        # Ensure probability is between 0 and 1
        default_probability = np.clip(default_probability, 0, 1)

        # Convert to non-default probability (higher is better)
        non_default_prob = 1 - default_probability

        # Apply non-linear transformation to spread scores
        # Use log-odds transformation for better distribution

        # Avoid log(0) by clipping
        non_default_prob = np.clip(non_default_prob, 0.01, 0.99)

        # Log-odds transformation
        log_odds = np.log(non_default_prob / (1 - non_default_prob))

        # Scale log-odds to 300-850 range
        # Typical log-odds range is approximately -4.5 to 4.5
        # Map this to credit score range
        normalized = (log_odds + 4.5) / 9.0  # Normalize to 0-1
        normalized = np.clip(normalized, 0, 1)

        # Convert to 300-850 scale
        credit_score = self.min_score + (normalized * self.score_range)

        # Round to nearest integer
        credit_score = np.round(credit_score).astype(int)

        return credit_score

    def score_to_category(self, credit_score):
        """
        Categorize credit score into risk levels

        Args:
            credit_score: int or array, credit score (300-850)

        Returns:
            str or array: Risk category
        """
        # Handle scalar values
        if isinstance(credit_score, (int, float, np.integer)):
            if credit_score < 580:
                return "Poor"
            elif credit_score < 670:
                return "Fair"
            elif credit_score < 740:
                return "Good"
            elif credit_score < 800:
                return "Very Good"
            else:
                return "Exceptional"
        else:
            # Vectorized version for arrays
            categories = np.empty(len(credit_score), dtype=object)
            categories[credit_score < 580] = "Poor"
            categories[(credit_score >= 580) & (credit_score < 670)] = "Fair"
            categories[(credit_score >= 670) & (credit_score < 740)] = "Good"
            categories[(credit_score >= 740) & (credit_score < 800)] = "Very Good"
            categories[credit_score >= 800] = "Exceptional"
            return categories

    def get_score_details(self, default_probability):
        """
        Get comprehensive score details

        Args:
            default_probability: float, probability of default (0-1)

        Returns:
            dict: Score details including score, category, and interpretation
        """
        score = self.probability_to_score(default_probability)
        category = self.score_to_category(score)

        return {
            'credit_score': int(score),
            'category': category,
            'default_probability': float(default_probability),
            'approval_likelihood': self._get_approval_likelihood(score)
        }

    def _get_approval_likelihood(self, credit_score):
        """Get loan approval likelihood based on score"""
        if credit_score >= 800:
            return "Excellent - Very High Approval Rate"
        elif credit_score >= 740:
            return "Very Good - High Approval Rate"
        elif credit_score >= 670:
            return "Good - Moderate Approval Rate"
        elif credit_score >= 580:
            return "Fair - Lower Approval Rate"
        else:
            return "Poor - Requires Improvement"


def add_credit_scores_to_data(data_path, output_path):
    """
    Add credit scores to the enriched dataset

    Args:
        data_path: Path to enriched data with default probabilities
        output_path: Path to save data with credit scores
    """
    print(f"Loading data from {data_path}...")
    df = pd.read_csv(data_path)

    print("Converting probabilities to credit scores...")
    converter = CreditScoreConverter()

    # Add credit scores
    df['credit_score'] = converter.probability_to_score(df['default_probability'])
    df['credit_category'] = converter.score_to_category(df['credit_score'])

    # Save
    print(f"Saving data to {output_path}...")
    df.to_csv(output_path, index=False)

    # Statistics
    print("\n" + "="*60)
    print("CREDIT SCORE STATISTICS")
    print("="*60)
    print(f"\nCredit Score Distribution:")
    print(df['credit_score'].describe())

    print(f"\nCredit Category Distribution:")
    print(df['credit_category'].value_counts().sort_index())

    print(f"\nAverage Credit Score by Risk Segment:")
    if 'risk_segment' in df.columns:
        print(df.groupby('risk_segment')['credit_score'].mean().sort_values())

    print(f"\n✅ Data saved to {output_path}")


if __name__ == "__main__":
    # Example usage
    converter = CreditScoreConverter()

    # Test various probabilities
    print("="*60)
    print("CREDIT SCORE CONVERSION EXAMPLES")
    print("="*60)

    test_probs = [0.01, 0.05, 0.10, 0.15, 0.25, 0.50, 0.75, 0.90]

    for prob in test_probs:
        details = converter.get_score_details(prob)
        print(f"\nDefault Probability: {prob:.2%}")
        print(f"  Credit Score: {details['credit_score']}")
        print(f"  Category: {details['category']}")
        print(f"  Approval Likelihood: {details['approval_likelihood']}")

    # Add scores to dataset
    print("\n" + "="*60)
    print("ADDING SCORES TO DATASET")
    print("="*60)

    data_path = Path('data/processed/rural_credit_with_repayment.csv')
    output_path = Path('data/processed/rural_credit_with_scores.csv')

    if data_path.exists():
        add_credit_scores_to_data(data_path, output_path)
    else:
        print(f"⚠️ Data file not found: {data_path}")
