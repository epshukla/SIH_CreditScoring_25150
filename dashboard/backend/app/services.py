"""
Business logic services for credit scoring
"""
import pandas as pd
import numpy as np
from pathlib import Path
import joblib

class CreditScoringService:
    """Service for credit scoring operations"""

    def __init__(self):
        self.data_path = Path(__file__).resolve().parent.parent.parent / 'data' / 'processed'
        self.models_path = Path(__file__).resolve().parent.parent.parent / 'models'
        self.df = None
        self.load_data()

    def load_data(self):
        """Load the enriched dataset"""
        try:
            enriched_file = self.data_path / 'rural_credit_enriched.csv'
            if enriched_file.exists():
                self.df = pd.read_csv(enriched_file)
            else:
                self.df = pd.DataFrame()  # Empty dataframe as placeholder
        except Exception as e:
            print(f"Error loading data: {e}")
            self.df = pd.DataFrame()

    def get_overall_stats(self):
        """Get overall statistics"""
        if self.df.empty:
            return {
                'total_beneficiaries': 0,
                'avg_credit_score': 0,
                'avg_wealth_index': 0,
                'avg_loan_amount': 0
            }

        return {
            'total_beneficiaries': len(self.df),
            'avg_credit_score': round(self.df['credit_readiness_score'].mean(), 2) if 'credit_readiness_score' in self.df.columns else 0,
            'avg_wealth_index': round(self.df['wealth_index'].mean(), 2) if 'wealth_index' in self.df.columns else 0,
            'avg_loan_amount': round(self.df['loan_amount'].mean(), 2) if 'loan_amount' in self.df.columns else 0,
            'total_loan_portfolio': round(self.df['loan_amount'].sum(), 2) if 'loan_amount' in self.df.columns else 0
        }

    def get_risk_segments(self):
        """Get risk segment distribution"""
        if self.df.empty or 'risk_segment' not in self.df.columns:
            return {
                'segments': [],
                'total': 0
            }

        segments = self.df['risk_segment'].value_counts().to_dict()
        segments_list = [
            {'name': k, 'count': int(v), 'percentage': round(v/len(self.df)*100, 2)}
            for k, v in segments.items()
        ]

        return {
            'segments': segments_list,
            'total': len(self.df)
        }

    def calculate_credit_score(self, data):
        """Calculate credit score for given beneficiary data"""
        # Placeholder for actual scoring logic
        # This will be implemented once the model is trained
        return {
            'credit_score': 0,
            'risk_segment': 'Unknown',
            'wealth_index': 0,
            'recommendation': 'Manual Review Required'
        }

    def get_beneficiaries(self, page=1, per_page=20, risk_filter=None):
        """Get paginated list of beneficiaries"""
        if self.df.empty:
            return {
                'data': [],
                'total': 0,
                'page': page,
                'per_page': per_page,
                'total_pages': 0
            }

        df_filtered = self.df.copy()

        # Apply risk filter if provided
        if risk_filter and 'risk_segment' in df_filtered.columns:
            df_filtered = df_filtered[df_filtered['risk_segment'] == risk_filter]

        total = len(df_filtered)
        total_pages = (total + per_page - 1) // per_page

        # Paginate
        start = (page - 1) * per_page
        end = start + per_page
        df_page = df_filtered.iloc[start:end]

        # Select columns to return
        columns_to_return = ['Id', 'age', 'sex', 'city', 'annual_income', 'loan_amount',
                            'credit_readiness_score', 'wealth_index', 'risk_segment']
        available_cols = [col for col in columns_to_return if col in df_page.columns]

        data = df_page[available_cols].to_dict('records')

        return {
            'data': data,
            'total': total,
            'page': page,
            'per_page': per_page,
            'total_pages': total_pages
        }

    def get_beneficiary_detail(self, beneficiary_id):
        """Get detailed information for a specific beneficiary"""
        if self.df.empty or 'Id' not in self.df.columns:
            raise ValueError("No data available")

        beneficiary = self.df[self.df['Id'] == beneficiary_id]

        if beneficiary.empty:
            raise ValueError(f"Beneficiary {beneficiary_id} not found")

        # Convert to dict and handle NaN values
        detail = beneficiary.iloc[0].to_dict()
        detail = {k: (None if pd.isna(v) else v) for k, v in detail.items()}

        return detail
