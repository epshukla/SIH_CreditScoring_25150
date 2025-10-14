"""
Credit Scoring Model Training Script
Trains XGBoost classifier with SHAP explainability for loan default prediction
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import joblib
import json
import warnings

from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import (
    roc_auc_score, roc_curve, precision_recall_curve,
    confusion_matrix, classification_report,
    precision_score, recall_score, f1_score, accuracy_score
)
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import xgboost as xgb
import shap

warnings.filterwarnings('ignore')
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Paths
DATA_PROCESSED = Path('data/processed')
MODELS_DIR = Path('models')
REPORTS_DIR = Path('reports')

class CreditScoringModel:
    """Credit scoring model trainer with XGBoost and SHAP explainability"""

    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.feature_names = None
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.models = {}
        self.best_model = None
        self.shap_explainer = None

    def load_and_prepare_data(self):
        """Load data and prepare features"""
        logger.info("Loading data...")
        self.df = pd.read_csv(self.data_path)
        logger.info(f"Loaded {len(self.df)} records with {len(self.df.columns)} columns")

        # Check target distribution
        logger.info(f"\nTarget distribution:")
        logger.info(f"{self.df['is_default'].value_counts()}")
        logger.info(f"Default rate: {self.df['is_default'].mean()*100:.2f}%")

        return self

    def select_features(self):
        """Select relevant features for modeling"""
        logger.info("\nSelecting features...")

        # Features to exclude
        exclude_features = [
            'Id', 'is_default', 'loan_status', 'default_probability',  # Target and identifiers
            'city',  # Too many categories, use risk_segment instead
        ]

        # Categorical features to encode
        categorical_features = [
            'sex', 'social_class', 'primary_business', 'secondary_business',
            'type_of_house', 'loan_purpose', 'wealth_category',
            'risk_segment', 'business_risk_level', 'income_diversification'
        ]

        # Numerical features
        numerical_features = [col for col in self.df.columns
                             if col not in exclude_features + categorical_features]

        logger.info(f"  - Numerical features: {len(numerical_features)}")
        logger.info(f"  - Categorical features: {len(categorical_features)}")

        # Create feature dataframe
        X = self.df.copy()

        # Encode categorical variables
        for cat_feat in categorical_features:
            if cat_feat in X.columns:
                le = LabelEncoder()
                X[cat_feat] = X[cat_feat].fillna('Unknown')
                X[cat_feat] = le.fit_transform(X[cat_feat].astype(str))
                self.label_encoders[cat_feat] = le

        # Select final features
        feature_columns = [col for col in X.columns if col not in exclude_features]
        X = X[feature_columns]

        # Handle missing values
        X = X.fillna(X.median(numeric_only=True))

        # Target variable
        y = self.df['is_default']

        self.feature_names = list(X.columns)
        logger.info(f"\nFinal feature count: {len(self.feature_names)}")

        return X, y

    def split_and_scale_data(self, X, y):
        """Split data and scale features"""
        logger.info("\nSplitting data (80/20 train/test with stratification)...")

        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        logger.info(f"  - Training set: {len(self.X_train)} samples")
        logger.info(f"  - Test set: {len(self.X_test)} samples")
        logger.info(f"  - Train default rate: {self.y_train.mean()*100:.2f}%")
        logger.info(f"  - Test default rate: {self.y_test.mean()*100:.2f}%")

        # Scale features
        logger.info("\nScaling features...")
        self.X_train_scaled = self.scaler.fit_transform(self.X_train)
        self.X_test_scaled = self.scaler.transform(self.X_test)

        return self

    def train_xgboost(self):
        """Train XGBoost classifier with hyperparameter tuning"""
        logger.info("\n" + "="*80)
        logger.info("TRAINING XGBOOST CLASSIFIER")
        logger.info("="*80)

        # Define parameter grid
        param_grid = {
            'max_depth': [3, 5, 7],
            'learning_rate': [0.01, 0.1, 0.3],
            'n_estimators': [100, 200],
            'min_child_weight': [1, 3],
            'subsample': [0.8, 1.0],
            'colsample_bytree': [0.8, 1.0]
        }

        # Base model
        xgb_model = xgb.XGBClassifier(
            random_state=42,
            eval_metric='logloss',
            use_label_encoder=False
        )

        # Grid search (limited for speed)
        logger.info("Performing grid search...")
        grid_search = GridSearchCV(
            xgb_model,
            {'max_depth': [5, 7], 'learning_rate': [0.1], 'n_estimators': [200]},
            cv=3,
            scoring='roc_auc',
            n_jobs=-1,
            verbose=1
        )

        grid_search.fit(self.X_train_scaled, self.y_train)

        logger.info(f"Best parameters: {grid_search.best_params_}")
        logger.info(f"Best CV AUC-ROC: {grid_search.best_score_:.4f}")

        self.models['xgboost'] = grid_search.best_estimator_

        return self

    def train_random_forest(self):
        """Train Random Forest classifier"""
        logger.info("\n" + "="*80)
        logger.info("TRAINING RANDOM FOREST CLASSIFIER")
        logger.info("="*80)

        rf_model = RandomForestClassifier(
            n_estimators=200,
            max_depth=10,
            min_samples_split=10,
            min_samples_leaf=5,
            random_state=42,
            n_jobs=-1
        )

        rf_model.fit(self.X_train_scaled, self.y_train)
        self.models['random_forest'] = rf_model

        logger.info("Random Forest trained successfully")

        return self

    def train_logistic_regression(self):
        """Train Logistic Regression (baseline)"""
        logger.info("\n" + "="*80)
        logger.info("TRAINING LOGISTIC REGRESSION (BASELINE)")
        logger.info("="*80)

        lr_model = LogisticRegression(
            max_iter=1000,
            random_state=42,
            n_jobs=-1
        )

        lr_model.fit(self.X_train_scaled, self.y_train)
        self.models['logistic_regression'] = lr_model

        logger.info("Logistic Regression trained successfully")

        return self

    def evaluate_models(self):
        """Evaluate all trained models"""
        logger.info("\n" + "="*80)
        logger.info("MODEL EVALUATION")
        logger.info("="*80)

        results = {}

        for name, model in self.models.items():
            logger.info(f"\n{name.upper()} Performance:")
            logger.info("-" * 60)

            # Predictions
            y_pred = model.predict(self.X_test_scaled)
            y_pred_proba = model.predict_proba(self.X_test_scaled)[:, 1]

            # Metrics
            accuracy = accuracy_score(self.y_test, y_pred)
            precision = precision_score(self.y_test, y_pred)
            recall = recall_score(self.y_test, y_pred)
            f1 = f1_score(self.y_test, y_pred)
            auc_roc = roc_auc_score(self.y_test, y_pred_proba)

            logger.info(f"  Accuracy:  {accuracy:.4f}")
            logger.info(f"  Precision: {precision:.4f}")
            logger.info(f"  Recall:    {recall:.4f}")
            logger.info(f"  F1-Score:  {f1:.4f}")
            logger.info(f"  AUC-ROC:   {auc_roc:.4f}")

            # Confusion matrix
            cm = confusion_matrix(self.y_test, y_pred)
            logger.info(f"\n  Confusion Matrix:")
            logger.info(f"    TN: {cm[0][0]:5d}  |  FP: {cm[0][1]:5d}")
            logger.info(f"    FN: {cm[1][0]:5d}  |  TP: {cm[1][1]:5d}")

            results[name] = {
                'accuracy': float(accuracy),
                'precision': float(precision),
                'recall': float(recall),
                'f1_score': float(f1),
                'auc_roc': float(auc_roc),
                'confusion_matrix': cm.tolist()
            }

        # Select best model (by AUC-ROC)
        best_model_name = max(results, key=lambda x: results[x]['auc_roc'])
        self.best_model = self.models[best_model_name]
        logger.info(f"\n✅ Best model: {best_model_name.upper()} (AUC-ROC: {results[best_model_name]['auc_roc']:.4f})")

        return results

    def create_shap_explainer(self):
        """Create SHAP explainer for model interpretability"""
        logger.info("\n" + "="*80)
        logger.info("CREATING SHAP EXPLAINER")
        logger.info("="*80)

        # Use a sample for SHAP (for speed)
        sample_size = min(1000, len(self.X_train_scaled))
        X_sample = self.X_train_scaled[:sample_size]

        logger.info(f"Creating SHAP explainer with {sample_size} samples...")

        try:
            self.shap_explainer = shap.TreeExplainer(self.best_model)
            logger.info("✅ SHAP explainer created successfully")
        except Exception as e:
            logger.warning(f"Could not create TreeExplainer: {e}")
            logger.info("Falling back to KernelExplainer...")
            self.shap_explainer = shap.KernelExplainer(
                self.best_model.predict_proba,
                X_sample
            )
            logger.info("✅ SHAP KernelExplainer created successfully")

        return self

    def save_models(self):
        """Save trained models and artifacts"""
        logger.info("\n" + "="*80)
        logger.info("SAVING MODELS")
        logger.info("="*80)

        MODELS_DIR.mkdir(exist_ok=True)

        # Save best model
        model_path = MODELS_DIR / 'credit_scoring_model.pkl'
        joblib.dump(self.best_model, model_path)
        logger.info(f"✅ Saved model: {model_path}")

        # Save scaler
        scaler_path = MODELS_DIR / 'credit_scoring_scaler.pkl'
        joblib.dump(self.scaler, scaler_path)
        logger.info(f"✅ Saved scaler: {scaler_path}")

        # Save feature names
        features_path = MODELS_DIR / 'feature_names.pkl'
        joblib.dump(self.feature_names, features_path)
        logger.info(f"✅ Saved feature names: {features_path}")

        # Save label encoders
        encoders_path = MODELS_DIR / 'label_encoders.pkl'
        joblib.dump(self.label_encoders, encoders_path)
        logger.info(f"✅ Saved label encoders: {encoders_path}")

        # Save SHAP explainer
        if self.shap_explainer:
            shap_path = MODELS_DIR / 'shap_explainer.pkl'
            joblib.dump(self.shap_explainer, shap_path)
            logger.info(f"✅ Saved SHAP explainer: {shap_path}")

        return self

    def save_performance_metrics(self, results):
        """Save performance metrics to JSON"""
        metrics_path = MODELS_DIR / 'model_performance.json'

        with open(metrics_path, 'w') as f:
            json.dump(results, f, indent=2)

        logger.info(f"✅ Saved performance metrics: {metrics_path}")

        return self


def main():
    """Main execution function"""
    logger.info("="*80)
    logger.info("CREDIT SCORING MODEL TRAINING")
    logger.info("="*80)

    # Initialize trainer
    data_path = DATA_PROCESSED / 'rural_credit_with_repayment.csv'
    trainer = CreditScoringModel(data_path)

    # Load and prepare data
    trainer.load_and_prepare_data()
    X, y = trainer.select_features()
    trainer.split_and_scale_data(X, y)

    # Train models
    trainer.train_xgboost()
    trainer.train_random_forest()
    trainer.train_logistic_regression()

    # Evaluate
    results = trainer.evaluate_models()

    # Create SHAP explainer
    trainer.create_shap_explainer()

    # Save everything
    trainer.save_models()
    trainer.save_performance_metrics(results)

    logger.info("\n" + "="*80)
    logger.info("✅ MODEL TRAINING COMPLETED SUCCESSFULLY")
    logger.info("="*80)
    logger.info("\nSaved artifacts:")
    logger.info("  - models/credit_scoring_model.pkl")
    logger.info("  - models/credit_scoring_scaler.pkl")
    logger.info("  - models/feature_names.pkl")
    logger.info("  - models/label_encoders.pkl")
    logger.info("  - models/shap_explainer.pkl")
    logger.info("  - models/model_performance.json")


if __name__ == "__main__":
    main()
