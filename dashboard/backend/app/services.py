"""
Business logic services for credit scoring
"""
import pandas as pd
import numpy as np
from pathlib import Path
import joblib
import json
from config.config import Config

class CreditScoringService:
    """Service for credit scoring operations"""

    def __init__(self):
        # Use centralized config paths
        self.data_path = Config.DATA_PROCESSED
        self.models_path = Config.MODELS_DIR
        self.df = None
        self.model = None
        self.shap_explainer = None
        self.feature_names = None
        self.label_encoders = {}
        self.load_data()
        self.load_models()

    def load_data(self):
        """Load the enriched dataset with credit scores"""
        try:
            # Try to load data with credit scores first
            scores_file = self.data_path / 'rural_credit_with_scores.csv'
            repayment_file = self.data_path / 'rural_credit_with_repayment.csv'
            enriched_file = self.data_path / 'rural_credit_enriched.csv'

            if scores_file.exists():
                print(f"Loading data from: {scores_file}")
                self.df = pd.read_csv(scores_file)
                print(f"Loaded {len(self.df)} beneficiaries with {len(self.df.columns)} columns")
            elif repayment_file.exists():
                print(f"Loading data from: {repayment_file}")
                self.df = pd.read_csv(repayment_file)
                print(f"Loaded {len(self.df)} beneficiaries (credit scores not yet calculated)")
            elif enriched_file.exists():
                print(f"Loading data from: {enriched_file}")
                self.df = pd.read_csv(enriched_file)
                print(f"Loaded {len(self.df)} beneficiaries (basic enriched data)")
            else:
                print("No data file found. Creating empty dataframe.")
                self.df = pd.DataFrame()
        except Exception as e:
            print(f"Error loading data: {e}")
            self.df = pd.DataFrame()

    def load_models(self):
        """Load ML models and SHAP explainer"""
        try:
            model_path = self.models_path / 'credit_scoring_model.pkl'
            shap_path = self.models_path / 'shap_explainer.pkl'
            features_path = self.models_path / 'feature_names.pkl'
            encoders_path = self.models_path / 'label_encoders.pkl'

            if model_path.exists():
                self.model = joblib.load(model_path)
                print(f"Loaded model from: {model_path}")

            if shap_path.exists():
                self.shap_explainer = joblib.load(shap_path)
                print(f"Loaded SHAP explainer from: {shap_path}")

            if features_path.exists():
                self.feature_names = joblib.load(features_path)
                print(f"Loaded feature names: {len(self.feature_names)} features")

            if encoders_path.exists():
                self.label_encoders = joblib.load(encoders_path)
                print(f"Loaded label encoders: {len(self.label_encoders)} encoders")
            else:
                self.label_encoders = {}
        except Exception as e:
            print(f"Error loading models: {e}")

    def get_overall_stats(self):
        """Get overall statistics"""
        if self.df.empty:
            return {
                'total_beneficiaries': 0,
                'avg_credit_score': 0,
                'avg_wealth_index': 0,
                'avg_loan_amount': 0,
                'total_loan_portfolio': 0,
                'default_rate': 0,
                'active_loans': 0
            }

        stats = {
            'total_beneficiaries': int(len(self.df)),
            'avg_credit_score': round(float(self.df['credit_score'].mean()), 2) if 'credit_score' in self.df.columns else 0,
            'avg_wealth_index': round(float(self.df['wealth_index'].mean()), 2) if 'wealth_index' in self.df.columns else 0,
            'avg_loan_amount': round(float(self.df['loan_amount'].mean()), 2) if 'loan_amount' in self.df.columns else 0,
            'total_loan_portfolio': round(float(self.df['loan_amount'].sum()), 2) if 'loan_amount' in self.df.columns else 0,
        }

        # Add default rate if available
        if 'is_default' in self.df.columns:
            stats['default_rate'] = round(float(self.df['is_default'].mean() * 100), 2)
        else:
            stats['default_rate'] = 0

        # Add active loans count
        if 'loan_status' in self.df.columns:
            stats['active_loans'] = int((self.df['loan_status'] == 'Current').sum())
        else:
            stats['active_loans'] = 0

        return stats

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

    def get_beneficiaries(self, page=1, per_page=20, **filters):
        """Get paginated list of beneficiaries with filtering"""
        if self.df.empty:
            return {
                'data': [],
                'total': 0,
                'page': page,
                'per_page': per_page,
                'total_pages': 0
            }

        df_filtered = self.df.copy()

        # Apply filters
        if filters.get('risk_segment') and 'risk_segment' in df_filtered.columns:
            df_filtered = df_filtered[df_filtered['risk_segment'] == filters['risk_segment']]

        if filters.get('gender') and 'sex' in df_filtered.columns:
            df_filtered = df_filtered[df_filtered['sex'] == filters['gender']]

        if filters.get('loan_status') and 'loan_status' in df_filtered.columns:
            df_filtered = df_filtered[df_filtered['loan_status'] == filters['loan_status']]

        if filters.get('credit_category') and 'credit_category' in df_filtered.columns:
            df_filtered = df_filtered[df_filtered['credit_category'] == filters['credit_category']]

        # Credit score range filter
        if 'credit_score' in df_filtered.columns:
            if filters.get('credit_score_min'):
                df_filtered = df_filtered[df_filtered['credit_score'] >= filters['credit_score_min']]
            if filters.get('credit_score_max'):
                df_filtered = df_filtered[df_filtered['credit_score'] <= filters['credit_score_max']]

        # Search filter (ID or city)
        if filters.get('search'):
            search_term = str(filters['search']).lower()
            if 'Id' in df_filtered.columns and 'city' in df_filtered.columns:
                df_filtered = df_filtered[
                    (df_filtered['Id'].astype(str).str.lower().str.contains(search_term, na=False)) |
                    (df_filtered['city'].astype(str).str.lower().str.contains(search_term, na=False))
                ]

        total = len(df_filtered)
        total_pages = (total + per_page - 1) // per_page

        # Paginate
        start = (page - 1) * per_page
        end = start + per_page
        df_page = df_filtered.iloc[start:end]

        # Select columns to return
        columns_to_return = ['Id', 'age', 'sex', 'city', 'annual_income', 'loan_amount',
                            'credit_score', 'credit_category', 'default_probability',
                            'loan_status', 'risk_segment', 'wealth_index']
        available_cols = [col for col in columns_to_return if col in df_page.columns]

        data = df_page[available_cols].fillna('').to_dict('records')

        # Convert numpy types to Python types for JSON serialization
        for record in data:
            for key, value in record.items():
                if pd.isna(value):
                    record[key] = None
                elif isinstance(value, (np.integer, np.floating)):
                    record[key] = float(value) if isinstance(value, np.floating) else int(value)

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
        detail = {k: (None if pd.isna(v) else (int(v) if isinstance(v, (np.integer, np.int64)) else (float(v) if isinstance(v, (np.floating, np.float64)) else v))) for k, v in detail.items()}

        return detail

    def get_credit_distribution(self):
        """Get credit score distribution for histogram"""
        if self.df.empty or 'credit_score' not in self.df.columns:
            return {'bins': [], 'counts': []}

        # Create bins for credit scores (300-850)
        bins = list(range(300, 851, 50))  # 50-point intervals
        counts, bin_edges = np.histogram(self.df['credit_score'], bins=bins)

        return {
            'bins': [f"{int(bins[i])}-{int(bins[i+1])}" for i in range(len(bins)-1)],
            'counts': [int(c) for c in counts],
            'bin_edges': [int(b) for b in bin_edges]
        }

    def get_city_analysis(self, top_n=20):
        """Get top N cities by beneficiary count"""
        if self.df.empty or 'city' not in self.df.columns:
            return []

        city_stats = self.df.groupby('city').agg({
            'Id': 'count',
            'credit_score': 'mean',
            'is_default': 'mean' if 'is_default' in self.df.columns else lambda x: 0
        }).reset_index()

        city_stats.columns = ['city', 'count', 'avg_credit_score', 'default_rate']
        city_stats['default_rate'] = city_stats['default_rate'] * 100
        city_stats = city_stats.sort_values('count', ascending=False).head(top_n)

        return city_stats.to_dict('records')

    def get_business_analysis(self):
        """Get business type analysis"""
        if self.df.empty or 'primary_business' not in self.df.columns:
            return []

        business_stats = self.df.groupby('primary_business').agg({
            'Id': 'count',
            'credit_score': 'mean',
            'loan_amount': 'mean',
            'is_default': 'mean' if 'is_default' in self.df.columns else lambda x: 0
        }).reset_index()

        business_stats.columns = ['business', 'count', 'avg_credit_score', 'avg_loan_amount', 'default_rate']
        business_stats['default_rate'] = business_stats['default_rate'] * 100
        business_stats = business_stats.sort_values('count', ascending=False)

        return business_stats.to_dict('records')

    def get_income_distribution(self):
        """Get income distribution"""
        if self.df.empty or 'annual_income' not in self.df.columns:
            return {'bins': [], 'counts': []}

        # Create income bins
        bins = [0, 25000, 50000, 75000, 100000, 150000, 200000, 500000]
        counts, bin_edges = np.histogram(self.df['annual_income'], bins=bins)

        bin_labels = []
        for i in range(len(bins)-1):
            if bins[i+1] >= 500000:
                bin_labels.append(f"₹{bins[i]//1000}k+")
            else:
                bin_labels.append(f"₹{bins[i]//1000}k-{bins[i+1]//1000}k")

        return {
            'bins': bin_labels,
            'counts': [int(c) for c in counts]
        }

    def get_portfolio_risk(self):
        """Get portfolio risk metrics"""
        if self.df.empty:
            return {
                'total_portfolio_value': 0,
                'amount_at_risk': 0,
                'expected_loss': 0,
                'high_risk_count': 0
            }

        total_portfolio = float(self.df['loan_amount'].sum()) if 'loan_amount' in self.df.columns else 0

        # Amount at risk (default probability > 15%)
        if 'default_probability' in self.df.columns:
            high_risk_df = self.df[self.df['default_probability'] > 0.15]
            amount_at_risk = float(high_risk_df['loan_amount'].sum()) if 'loan_amount' in high_risk_df.columns else 0

            # Expected loss = sum of (loan_amount × default_probability)
            expected_loss = float((self.df['loan_amount'] * self.df['default_probability']).sum())
        else:
            amount_at_risk = 0
            expected_loss = 0

        # High risk count (credit score < 600)
        if 'credit_score' in self.df.columns:
            high_risk_count = int((self.df['credit_score'] < 600).sum())
        else:
            high_risk_count = 0

        return {
            'total_portfolio_value': round(total_portfolio, 2),
            'amount_at_risk': round(amount_at_risk, 2),
            'expected_loss': round(expected_loss, 2),
            'high_risk_count': high_risk_count
        }

    def get_watchlist(self, limit=50):
        """Get high-risk beneficiaries watchlist"""
        if self.df.empty:
            return []

        # Filter high-risk beneficiaries
        watchlist_df = self.df.copy()

        # Criteria: credit score < 600 OR default probability > 20% OR days past due > 30
        conditions = []
        if 'credit_score' in watchlist_df.columns:
            conditions.append(watchlist_df['credit_score'] < 600)
        if 'default_probability' in watchlist_df.columns:
            conditions.append(watchlist_df['default_probability'] > 0.20)
        if 'days_past_due' in watchlist_df.columns:
            conditions.append(watchlist_df['days_past_due'] > 30)

        if conditions:
            watchlist_df = watchlist_df[np.logical_or.reduce(conditions)]

        # Select relevant columns
        columns = ['Id', 'age', 'city', 'credit_score', 'default_probability',
                   'loan_amount', 'days_past_due', 'loan_status', 'risk_segment']
        available_cols = [col for col in columns if col in watchlist_df.columns]

        watchlist_df = watchlist_df[available_cols].head(limit)

        return watchlist_df.to_dict('records')

    def get_metadata(self):
        """Get dataset and model metadata from JSON file"""
        try:
            metadata_path = Config.BASE_DIR / 'data' / 'dataset_metadata.json'
            if metadata_path.exists():
                with open(metadata_path, 'r') as f:
                    return json.load(f)
            else:
                print(f"Metadata file not found at: {metadata_path}")
                return {
                    "datasets": {},
                    "models": {},
                    "metrics": {}
                }
        except Exception as e:
            print(f"Error loading metadata: {e}")
            return {
                "datasets": {},
                "models": {},
                "metrics": {}
            }

    def get_shap_explanation(self, beneficiary_id):
        """Get SHAP explanation for a specific beneficiary"""
        try:
            if self.df.empty or 'Id' not in self.df.columns:
                raise ValueError("No data available")

            if self.shap_explainer is None:
                raise ValueError("SHAP explainer not loaded")

            if self.feature_names is None:
                raise ValueError("Feature names not loaded")

            # Get beneficiary data
            beneficiary = self.df[self.df['Id'] == beneficiary_id]
            if beneficiary.empty:
                raise ValueError(f"Beneficiary {beneficiary_id} not found")

            # Prepare features for SHAP
            # Use the same features that were used during training
            X = beneficiary[self.feature_names].iloc[0:1].copy()

            # Encode categorical features using label encoders
            for col in self.feature_names:
                if col in self.label_encoders:
                    try:
                        # Transform categorical values to numerical
                        X[col] = self.label_encoders[col].transform(X[col].astype(str))
                    except Exception as e:
                        print(f"Warning: Could not encode {col}: {e}")
                        # If encoding fails, use 0 as default
                        X[col] = 0

            # Get SHAP values
            shap_values = self.shap_explainer.shap_values(X)

            # If shap_values is a list (for multi-class), take the positive class
            if isinstance(shap_values, list):
                shap_values = shap_values[1]  # Positive class (default)

            # Get base value (expected value)
            if hasattr(self.shap_explainer, 'expected_value'):
                base_value = self.shap_explainer.expected_value
                if isinstance(base_value, (list, np.ndarray)):
                    base_value = float(base_value[1])  # Positive class
                else:
                    base_value = float(base_value)
            else:
                base_value = 0.0

            # Create feature impact list
            feature_impacts = []
            for i, feature_name in enumerate(self.feature_names):
                feature_impacts.append({
                    'feature': feature_name,
                    'value': float(X.iloc[0, i]) if not pd.isna(X.iloc[0, i]) else 0.0,
                    'impact': float(shap_values[0, i]) if shap_values.ndim > 1 else float(shap_values[i])
                })

            # Sort by absolute impact
            feature_impacts.sort(key=lambda x: abs(x['impact']), reverse=True)

            return {
                'beneficiary_id': int(beneficiary_id),
                'base_value': base_value,
                'prediction': float(beneficiary['default_probability'].iloc[0]) if 'default_probability' in beneficiary.columns else None,
                'credit_score': int(beneficiary['credit_score'].iloc[0]) if 'credit_score' in beneficiary.columns else None,
                'feature_impacts': feature_impacts[:20],  # Top 20 features
                'total_features': len(self.feature_names)
            }

        except Exception as e:
            print(f"Error getting SHAP explanation: {e}")
            raise ValueError(f"Failed to generate SHAP explanation: {str(e)}")

    def get_model_performance(self):
        """Get model performance metrics"""
        try:
            perf_path = self.models_path / 'model_performance.json'
            if perf_path.exists():
                with open(perf_path, 'r') as f:
                    return json.load(f)
            else:
                return {
                    "error": "Model performance data not found"
                }
        except Exception as e:
            print(f"Error loading model performance: {e}")
            return {"error": str(e)}

    def get_feature_importance(self):
        """Get feature importance from the model"""
        try:
            if self.model is None:
                raise ValueError("Model not loaded")

            if self.feature_names is None:
                raise ValueError("Feature names not loaded")

            # Get feature importance from XGBoost
            if hasattr(self.model, 'feature_importances_'):
                importances = self.model.feature_importances_
            elif hasattr(self.model, 'get_score'):
                # XGBoost get_score method
                importance_dict = self.model.get_score(importance_type='weight')
                importances = [importance_dict.get(f, 0) for f in self.feature_names]
            else:
                raise ValueError("Model does not support feature importance")

            # Create list of feature importance tuples
            feature_importance = [
                {
                    'feature': self.feature_names[i],
                    'importance': float(importances[i])
                }
                for i in range(len(self.feature_names))
            ]

            # Sort by importance
            feature_importance.sort(key=lambda x: x['importance'], reverse=True)

            return {
                'features': feature_importance[:20],  # Top 20 features
                'total_features': len(self.feature_names)
            }

        except Exception as e:
            print(f"Error getting feature importance: {e}")
            raise ValueError(f"Failed to get feature importance: {str(e)}")
