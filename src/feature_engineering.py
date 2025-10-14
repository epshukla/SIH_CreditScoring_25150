"""
Feature Engineering Module for Credit Scoring System
Creates advanced features for credit scoring model
"""

import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
import logging
import joblib

warnings.filterwarnings('ignore')
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Paths
DATA_PROCESSED = Path('data/processed')
MODELS = Path('models')


class WealthIndexBuilder:
    """Build comprehensive wealth index from household features"""

    def __init__(self, rural_credit_df):
        self.df = rural_credit_df.copy()
        self.wealth_index = None

    def create_housing_score(self):
        """Create score from housing features"""
        logger.info("Creating housing score...")

        # Home ownership (0 or 1)
        self.df['housing_score'] = self.df['home_ownership'] * 20  # Max 20 points

        # House area (normalized to 0-30 scale)
        if self.df['house_area'].max() > 0:
            self.df['housing_score'] += (self.df['house_area'] / self.df['house_area'].max()) * 30

        # Amenities (each worth 10 points)
        self.df['housing_score'] += self.df['sanitary_availability'] * 10
        self.df['housing_score'] += self.df['water_availabity'] * 10

        # Type of house (categorical - convert to score)
        house_type_scores = {
            'Pucca': 20,
            'Semi-Pucca': 10,
            'Kutcha': 5,
            'Unknown': 7.5
        }

        self.df['house_type_score'] = self.df['type_of_house'].map(
            lambda x: house_type_scores.get(x, 7.5) if pd.notna(x) else 7.5
        )
        self.df['housing_score'] += self.df['house_type_score']

        logger.info(f"  - Housing score range: {self.df['housing_score'].min():.2f} - {self.df['housing_score'].max():.2f}")
        return self

    def create_economic_score(self):
        """Create score from economic indicators"""
        logger.info("Creating economic score...")

        # Income level (normalized to 0-40 scale)
        if self.df['annual_income'].max() > 0:
            self.df['economic_score'] = (self.df['annual_income'] / self.df['annual_income'].quantile(0.95)) * 40
            self.df['economic_score'] = self.df['economic_score'].clip(upper=40)

        # Income-expense ratio (normalized to 0-20 scale)
        if 'income_expense_ratio' in self.df.columns:
            # Higher ratio = better financial health
            ratio_normalized = (self.df['income_expense_ratio'] / self.df['income_expense_ratio'].quantile(0.95)) * 20
            self.df['economic_score'] += ratio_normalized.clip(upper=20)

        # Business diversity (secondary income adds 10 points)
        if 'has_secondary_income' in self.df.columns:
            self.df['economic_score'] += self.df['has_secondary_income'] * 10

        logger.info(f"  - Economic score range: {self.df['economic_score'].min():.2f} - {self.df['economic_score'].max():.2f}")
        return self

    def create_dependency_score(self):
        """Create score from dependency ratio (inverse - lower dependency = higher score)"""
        logger.info("Creating dependency score...")

        # Lower dependency ratio = higher score (max 20 points)
        if 'dependency_ratio' in self.df.columns:
            # Inverse relationship - low dependency = high score
            self.df['dependency_score'] = 20 / (1 + self.df['dependency_ratio'])
        else:
            self.df['dependency_score'] = 10  # Default mid-score

        logger.info(f"  - Dependency score range: {self.df['dependency_score'].min():.2f} - {self.df['dependency_score'].max():.2f}")
        return self

    def calculate_composite_wealth_index(self):
        """Calculate final composite wealth index (0-100 scale)"""
        logger.info("Calculating composite wealth index...")

        # Sum all component scores
        self.df['wealth_index'] = (
            self.df['housing_score'] +
            self.df['economic_score'] +
            self.df['dependency_score']
        )

        # Normalize to 0-100 scale
        max_possible = 100  # 90 (housing) + 70 (economic) + 20 (dependency) = 180, but we'll normalize
        if self.df['wealth_index'].max() > 0:
            self.df['wealth_index'] = (self.df['wealth_index'] / self.df['wealth_index'].max()) * 100

        # Categorize into wealth categories
        self.df['wealth_category'] = pd.cut(
            self.df['wealth_index'],
            bins=[0, 25, 50, 75, 100],
            labels=['Low', 'Lower-Middle', 'Middle', 'Upper-Middle']
        )

        logger.info(f"  - Wealth index: Mean={self.df['wealth_index'].mean():.2f}, Std={self.df['wealth_index'].std():.2f}")
        logger.info(f"  - Wealth category distribution:")
        logger.info(f"\n{self.df['wealth_category'].value_counts()}")

        return self

    def get_enriched_dataframe(self):
        """Return dataframe with wealth features"""
        return self.df


class IncomeEstimator:
    """Estimate income from electricity consumption patterns"""

    def __init__(self, electricity_df, rural_credit_df=None):
        self.electricity_df = electricity_df.copy()
        self.rural_df = rural_credit_df.copy() if rural_credit_df is not None else None
        self.model = None
        self.scaler = StandardScaler()
        self.feature_importance = None

    def prepare_training_data(self):
        """Prepare data for income estimation model"""
        logger.info("Preparing training data for income estimation...")

        # Features from electricity data
        feature_cols = [
            'Fan', 'Refrigerator', 'AirConditioner', 'Television', 'Monitor',
            'MotorPump', 'MonthlyHours', 'TariffRate', 'ElectricityBill',
            'appliance_wealth_score', 'total_appliances', 'consumption_per_appliance'
        ]

        X = self.electricity_df[feature_cols].copy()

        # Target: Estimated monthly income (we'll create synthetic target for now)
        # In real scenario, this would be from validated income data
        # For now, we'll estimate based on bill amount and wealth index
        self.electricity_df['estimated_monthly_income'] = (
            self.electricity_df['ElectricityBill'] * 2.5 +  # Bill amount correlates with income
            self.electricity_df['appliance_wealth_score'] * 50 +  # Wealth score
            np.random.normal(5000, 1000, len(self.electricity_df))  # Add some variance
        )

        y = self.electricity_df['estimated_monthly_income']

        logger.info(f"  - Training set: {len(X)} samples, {len(feature_cols)} features")
        logger.info(f"  - Target income range: ₹{y.min():.2f} - ₹{y.max():.2f}")

        return X, y, feature_cols

    def train_income_model(self):
        """Train Random Forest model to estimate income"""
        logger.info("Training income estimation model...")

        X, y, feature_cols = self.prepare_training_data()

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)

        # Train model
        self.model = RandomForestRegressor(
            n_estimators=100,
            max_depth=15,
            min_samples_split=10,
            min_samples_leaf=5,
            random_state=42,
            n_jobs=-1
        )

        self.model.fit(X_train_scaled, y_train)

        # Evaluate
        train_pred = self.model.predict(X_train_scaled)
        test_pred = self.model.predict(X_test_scaled)

        train_mae = mean_absolute_error(y_train, train_pred)
        test_mae = mean_absolute_error(y_test, test_pred)
        test_rmse = np.sqrt(mean_squared_error(y_test, test_pred))
        test_r2 = r2_score(y_test, test_pred)

        # Calculate MAPE
        test_mape = np.mean(np.abs((y_test - test_pred) / y_test)) * 100

        logger.info(f"  - Train MAE: ₹{train_mae:.2f}")
        logger.info(f"  - Test MAE: ₹{test_mae:.2f}")
        logger.info(f"  - Test RMSE: ₹{test_rmse:.2f}")
        logger.info(f"  - Test R²: {test_r2:.4f}")
        logger.info(f"  - Test MAPE: {test_mape:.2f}%")

        # Feature importance
        self.feature_importance = pd.DataFrame({
            'feature': feature_cols,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)

        logger.info(f"\n  - Top 5 features:")
        logger.info(f"\n{self.feature_importance.head()}")

        return self

    def save_model(self):
        """Save trained model and scaler"""
        logger.info("Saving income estimation model...")
        MODELS.mkdir(exist_ok=True)

        joblib.dump(self.model, MODELS / 'income_estimator_model.pkl')
        joblib.dump(self.scaler, MODELS / 'income_estimator_scaler.pkl')

        logger.info(f"  - Model saved to {MODELS / 'income_estimator_model.pkl'}")
        return self

    def predict_income(self, electricity_features):
        """Predict income from electricity consumption features"""
        if self.model is None:
            raise ValueError("Model not trained yet!")

        features_scaled = self.scaler.transform(electricity_features)
        predictions = self.model.predict(features_scaled)

        return predictions


class CompositeFeatureBuilder:
    """Build composite features combining multiple datasets"""

    def __init__(self, rural_df, farmers_df, electricity_df):
        self.rural_df = rural_df.copy()
        self.farmers_df = farmers_df.copy()
        self.electricity_df = electricity_df.copy()

    def create_credit_readiness_score(self):
        """Create overall credit readiness score"""
        logger.info("Creating credit readiness score...")

        # Components:
        # 1. Loan affordability (40 points)
        if 'emi_to_income_ratio' in self.rural_df.columns:
            # Lower EMI/Income ratio = higher score
            self.rural_df['affordability_score'] = 40 / (1 + self.rural_df['emi_to_income_ratio'])
        else:
            self.rural_df['affordability_score'] = 20

        # 2. Financial stability (30 points)
        if 'income_expense_ratio' in self.rural_df.columns:
            # Higher income/expense ratio = higher score
            ratio_normalized = self.rural_df['income_expense_ratio'] / self.rural_df['income_expense_ratio'].quantile(0.90)
            self.rural_df['stability_score'] = (ratio_normalized * 30).clip(upper=30)
        else:
            self.rural_df['stability_score'] = 15

        # 3. Wealth index (30 points)
        if 'wealth_index' in self.rural_df.columns:
            self.rural_df['wealth_score'] = (self.rural_df['wealth_index'] / 100) * 30
        else:
            self.rural_df['wealth_score'] = 15

        # Composite credit readiness score (0-100)
        self.rural_df['credit_readiness_score'] = (
            self.rural_df['affordability_score'] +
            self.rural_df['stability_score'] +
            self.rural_df['wealth_score']
        )

        logger.info(f"  - Credit readiness score: Mean={self.rural_df['credit_readiness_score'].mean():.2f}")

        return self

    def create_risk_segments(self):
        """Create risk segmentation categories"""
        logger.info("Creating risk segments...")

        # Based on credit readiness score and wealth index
        if 'credit_readiness_score' in self.rural_df.columns and 'wealth_index' in self.rural_df.columns:

            def assign_risk_segment(row):
                score = row['credit_readiness_score']
                wealth = row['wealth_index']

                if score >= 70 and wealth < 50:
                    return 'Low Risk - High Need'
                elif score >= 70 and wealth >= 50:
                    return 'Low Risk - Low Need'
                elif score < 70 and wealth < 50:
                    return 'High Risk - High Need'
                else:
                    return 'High Risk - Low Need'

            self.rural_df['risk_segment'] = self.rural_df.apply(assign_risk_segment, axis=1)

            logger.info(f"  - Risk segment distribution:")
            logger.info(f"\n{self.rural_df['risk_segment'].value_counts()}")

        return self

    def add_business_stability_features(self):
        """Add business and economic stability features"""
        logger.info("Adding business stability features...")

        # Business type risk scoring
        low_risk_businesses = ['Govt Service', 'Private Service', 'Teaching']
        medium_risk_businesses = ['Tailoring', 'Handloom Work', 'Petty shop']
        # Others are considered higher risk

        if 'primary_business' in self.rural_df.columns:
            self.rural_df['business_risk_level'] = self.rural_df['primary_business'].apply(
                lambda x: 'Low' if x in low_risk_businesses else ('Medium' if x in medium_risk_businesses else 'High')
            )

        # Business diversity advantage
        if 'has_secondary_income' in self.rural_df.columns:
            self.rural_df['income_diversification'] = self.rural_df['has_secondary_income'].map({
                1: 'Diversified',
                0: 'Single Source'
            })

        logger.info("  - Business stability features added")
        return self

    def get_final_dataset(self):
        """Return final enriched dataset"""
        return self.rural_df


def main():
    """Main execution function"""
    logger.info("="*80)
    logger.info("STARTING FEATURE ENGINEERING PIPELINE")
    logger.info("="*80)

    # Load cleaned data
    logger.info("\nLoading cleaned datasets...")
    rural_df = pd.read_csv(DATA_PROCESSED / 'rural_credit_cleaned.csv')
    farmers_df = pd.read_csv(DATA_PROCESSED / 'farmers_features.csv')
    electricity_df = pd.read_csv(DATA_PROCESSED / 'electricity_bills_cleaned.csv')
    logger.info(f"  - Rural Credit: {len(rural_df)} records")
    logger.info(f"  - Farmers: {len(farmers_df)} records")
    logger.info(f"  - Electricity: {len(electricity_df)} records")

    # 1. Build Wealth Index
    logger.info("\n1. BUILDING WEALTH INDEX")
    logger.info("-"*80)
    wealth_builder = WealthIndexBuilder(rural_df)
    wealth_builder.create_housing_score() \
                  .create_economic_score() \
                  .create_dependency_score() \
                  .calculate_composite_wealth_index()

    rural_df_enriched = wealth_builder.get_enriched_dataframe()

    # 2. Train Income Estimation Model
    logger.info("\n2. TRAINING INCOME ESTIMATION MODEL")
    logger.info("-"*80)
    income_estimator = IncomeEstimator(electricity_df, rural_df_enriched)
    income_estimator.train_income_model().save_model()

    # 3. Build Composite Features
    logger.info("\n3. BUILDING COMPOSITE FEATURES")
    logger.info("-"*80)
    composite_builder = CompositeFeatureBuilder(rural_df_enriched, farmers_df, electricity_df)
    composite_builder.create_credit_readiness_score() \
                     .create_risk_segments() \
                     .add_business_stability_features()

    final_df = composite_builder.get_final_dataset()

    # Save final enriched dataset
    logger.info("\nSaving final enriched dataset...")
    final_df.to_csv(DATA_PROCESSED / 'rural_credit_enriched.csv', index=False)
    logger.info(f"  - Saved to {DATA_PROCESSED / 'rural_credit_enriched.csv'}")
    logger.info(f"  - Final dataset: {len(final_df)} records, {len(final_df.columns)} features")

    # Save feature list
    feature_list = pd.DataFrame({
        'feature_name': final_df.columns,
        'data_type': final_df.dtypes.values,
        'non_null_count': final_df.count().values,
        'missing_pct': ((len(final_df) - final_df.count()) / len(final_df) * 100).values
    })
    feature_list.to_csv(DATA_PROCESSED / 'feature_list.csv', index=False)
    logger.info(f"  - Feature list saved to {DATA_PROCESSED / 'feature_list.csv'}")

    logger.info("\n" + "="*80)
    logger.info("FEATURE ENGINEERING PIPELINE COMPLETED")
    logger.info("="*80)

    # Summary statistics
    logger.info("\nFINAL DATASET SUMMARY:")
    logger.info(f"  - Total Records: {len(final_df):,}")
    logger.info(f"  - Total Features: {len(final_df.columns)}")
    logger.info(f"  - Key Engineered Features:")
    logger.info(f"    - Wealth Index (mean: {final_df['wealth_index'].mean():.2f})")
    logger.info(f"    - Credit Readiness Score (mean: {final_df['credit_readiness_score'].mean():.2f})")
    logger.info(f"\n  - Risk Segment Breakdown:")
    logger.info(f"\n{final_df['risk_segment'].value_counts()}")


if __name__ == "__main__":
    main()
