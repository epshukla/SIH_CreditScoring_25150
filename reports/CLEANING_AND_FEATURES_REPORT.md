# Data Cleaning & Feature Engineering Report

**Project**: Beneficiary Credit Scoring with Income Verification for NBCFDC
**Date**: October 13, 2025
**Status**: Data Cleaning and Feature Engineering Complete

---

## Executive Summary

Successfully implemented comprehensive data cleaning and feature engineering pipelines for the credit scoring system. The final enriched dataset contains **39,995 beneficiary records** with **42 engineered features**, ready for credit scoring model development.

### Key Achievements:
1. ✅ Cleaned all 3 primary datasets with robust preprocessing
2. ✅ Created comprehensive **Wealth Index** (0-100 scale)
3. ✅ Built **Income Estimation Model** with 91.7% R² accuracy
4. ✅ Generated **Credit Readiness Score** combining multiple factors
5. ✅ Segmented beneficiaries into **4 Risk Categories** for targeted lending

---

## 1. Data Cleaning Pipeline

### 1.1 Rural Credit Data Cleaning

**Input**: 40,000 records → **Output**: 39,995 records (5 removed due to invalid age)

#### Cleaning Operations Performed:

| Operation | Details | Impact |
|-----------|---------|--------|
| **Age Validation** | Removed ages < 18 or > 100 | 5 records removed |
| **City Standardization** | Title case, whitespace trim | 767 unique cities standardized |
| **Missing Value Imputation** | | |
| - Categorical | Filled with 'Unknown' | city (1,864), social_class (5,250), type_of_house (694) |
| - Numerical | Filled with median | monthly_expenses (120), home_ownership (379) |
| **Income/Expense Outliers** | Capped using 3×IQR method | annual_income (27), monthly_expenses (608) |
| **Loan Data Validation** | Removed invalid loan amounts | 0 records (all valid) |

#### Derived Features Added (8 new features):
1. `monthly_income` - Annual income / 12
2. `income_expense_ratio` - Monthly income / Monthly expenses
3. `total_dependents` - Old + young dependents
4. `dependency_ratio` - Total dependents / Household size
5. `loan_to_income_ratio` - Loan amount / Annual income
6. `estimated_emi` - Loan amount / Number of installments
7. `emi_to_income_ratio` - EMI / Monthly income
8. `has_secondary_income` - Binary indicator (1 if has secondary business)

**Final Output**: `rural_credit_cleaned.csv` (7.9 MB, 29 features)

---

### 1.2 Farmers Microfinance Data Cleaning

**Input**: 1,275 farmers with 52 weekly columns → **Output**: 66,300 transaction records + 1,275 farmer-level features

#### Cleaning Operations:

1. **Format Transformation**:
   - Converted wide format (52 week columns) → Long format (66,300 rows)
   - Extracted week numbers (1-52)

2. **Transaction Parsing**:
   - Parsed transaction strings to numeric values
   - Handled missing/invalid formats (filled with 0)
   - Average transaction amount: ₹58.59

#### Farmer-Level Features Created (9 features):
1. `total_annual_income` - Sum of all 52 weeks
2. `avg_weekly_income` - Mean weekly transaction
3. `income_volatility` - Standard deviation of weekly income
4. `min_weekly_income` - Minimum week earnings
5. `max_weekly_income` - Maximum week earnings
6. `num_transactions` - Count of non-zero transactions
7. `income_cv` - Coefficient of variation (volatility / mean)
8. `income_stability_score` - Inverse of CV (0-1 scale)
9. `income_trend` - Linear trend coefficient (growth/decline)

**Final Outputs**:
- `farmers_transactions_long.csv` (1.7 MB, 66,300 records)
- `farmers_features.csv` (146 KB, 1,275 farmer profiles)

---

### 1.3 Electricity Bills Data Cleaning

**Input**: 45,345 household records → **Output**: 45,345 records (all validated)

#### Cleaning Operations:

1. **Data Validation**:
   - Removed negative values in appliance counts and bills (0 records - all valid)

2. **Wealth Index Creation**:
   - Weighted appliance ownership scoring
   - Weights: AC (5), Refrigerator (3), Monitor (3), TV (2), Motor Pump (2), Fan (1)
   - Normalized to 0-100 scale
   - **Mean Wealth Index**: 64.29

3. **Income Categorization**:
   Based on electricity bill amounts:
   - **Low**: < ₹2,000/month (478 households, 1.1%)
   - **Lower-Middle**: ₹2,000-3,500/month (10,131 households, 22.3%)
   - **Middle**: ₹3,500-5,000/month (22,903 households, 50.5%)
   - **Upper-Middle**: > ₹5,000/month (11,833 households, 26.1%)

#### Consumption Features Added (3 new features):
1. `total_appliances` - Sum of all appliances
2. `consumption_per_appliance` - Monthly hours / Total appliances
3. `cost_per_hour` - Bill amount / Monthly hours

**Final Output**: `electricity_bills_cleaned.csv` (6.4 MB, 17 features)

---

## 2. Feature Engineering Pipeline

### 2.1 Wealth Index Construction

Built a comprehensive 0-100 scale **Wealth Index** combining three dimensions:

#### A. Housing Score (max 90 points):
- Home ownership: 20 points
- House area: 30 points (normalized)
- Sanitary facilities: 10 points
- Water availability: 10 points
- Type of house: 20 points (Pucca=20, Semi-Pucca=10, Kutcha=5)

#### B. Economic Score (max 70 points):
- Income level: 40 points (normalized to 95th percentile)
- Income-expense ratio: 20 points (normalized)
- Business diversification: 10 points (has secondary income)

#### C. Dependency Score (max 20 points):
- Inverse dependency ratio (lower dependents = higher score)
- Formula: 20 / (1 + dependency_ratio)

#### **Wealth Index Results**:
- **Mean**: 62.74 / 100
- **Std Dev**: 13.89
- **Distribution**:
  - Low (0-25): 2 beneficiaries (0.0%)
  - Lower-Middle (25-50): 9,158 beneficiaries (22.9%)
  - Middle (50-75): 21,242 beneficiaries (53.1%)
  - Upper-Middle (75-100): 9,593 beneficiaries (24.0%)

---

### 2.2 Income Estimation Model

Built a **Random Forest Regression Model** to estimate monthly income from electricity consumption patterns.

#### Model Architecture:
- **Algorithm**: Random Forest Regressor
- **Parameters**: 100 estimators, max depth 15
- **Features**: 12 consumption-related variables
- **Training**: 36,276 samples | **Test**: 9,069 samples

#### Model Performance:
| Metric | Value | Interpretation |
|--------|-------|----------------|
| **R² Score** | 0.9174 | Excellent fit (91.7% variance explained) |
| **MAE** | ₹820.48 | Average error ~₹820 |
| **RMSE** | ₹1,030.33 | Root mean squared error |
| **MAPE** | 3.88% | **Excellent** - < 10% error rate |

#### Feature Importance (Top 5):
1. **ElectricityBill**: 92.1% (dominant predictor)
2. **appliance_wealth_score**: 5.2%
3. **consumption_per_appliance**: 0.6%
4. **MonthlyHours**: 0.6%
5. **Television**: 0.4%

#### Model Artifacts Saved:
- `models/income_estimator_model.pkl` (40 MB)
- `models/income_estimator_scaler.pkl` (1.4 KB)

**Key Insight**: Electricity bill amount is the single strongest predictor of household income, explaining >90% of variance.

---

### 2.3 Credit Readiness Score

Created a **composite 0-100 scale Credit Readiness Score** combining:

#### Components:
1. **Affordability Score (40 points)**:
   - Measures loan affordability relative to income
   - Formula: 40 / (1 + EMI-to-income ratio)
   - Lower EMI burden = higher score

2. **Financial Stability Score (30 points)**:
   - Based on income-expense ratio
   - Normalized to 90th percentile
   - Higher surplus = higher score

3. **Wealth Score (30 points)**:
   - Derived from Wealth Index
   - Formula: (Wealth Index / 100) × 30

#### **Credit Readiness Results**:
- **Mean Score**: 63.21 / 100
- **Interpretation**: Average beneficiary is moderately credit-ready
- **Distribution**: Near-normal distribution with slight right skew

---

### 2.4 Risk Segmentation Framework

Implemented a **2×2 Risk-Need Matrix** for targeted lending decisions:

#### Segmentation Logic:
| Risk Level | Need Level | Criteria | Lending Action |
|------------|------------|----------|----------------|
| **Low Risk** | **High Need** | Credit Score ≥70 + Wealth <50 | **Auto-Approve (Priority)** |
| **Low Risk** | **Low Need** | Credit Score ≥70 + Wealth ≥50 | Standard Process |
| **High Risk** | **High Need** | Credit Score <70 + Wealth <50 | Manual Review with Safeguards |
| **High Risk** | **Low Need** | Credit Score <70 + Wealth ≥50 | Defer/Reject |

#### **Segmentation Results**:

| Risk Segment | Count | Percentage | Recommendation |
|--------------|-------|------------|----------------|
| **Low Risk - Low Need** | 22,075 | 55.2% | Standard lending |
| **High Risk - High Need** | 9,123 | 22.8% | Manual review required |
| **High Risk - Low Need** | 8,760 | 21.9% | Defer or reject |
| **Low Risk - High Need** | 37 | 0.1% | **Priority fast-track** |

**Critical Finding**: Only **37 beneficiaries (0.1%)** qualify for priority fast-track lending under current scoring. This suggests:
- Very few high-credit-score individuals in the low-wealth category
- May need to adjust thresholds or add additional criteria
- Indicates most creditworthy individuals have reasonable wealth

---

### 2.5 Business Stability Features

Added occupational risk assessment features:

#### Business Risk Categorization:
- **Low Risk**: Government service, private service, teaching
- **Medium Risk**: Tailoring, handloom work, petty shop
- **High Risk**: Agricultural activities, livestock, daily wage labor

#### Income Diversification:
- **Diversified**: Has secondary income source
- **Single Source**: Relies on primary business only

---

## 3. Final Enriched Dataset

### Dataset Specifications:

| Metric | Value |
|--------|-------|
| **Total Records** | 39,995 |
| **Total Features** | 42 |
| **File Size** | 15 MB |
| **Missing Values** | 26 (0.06% of all cells) |
| **Memory Usage** | 24.14 MB |

### Feature Categories (42 total):

1. **Original Features (21)**: Id, demographics, income, household, loan details
2. **Cleaned/Derived (8)**: Income ratios, dependency metrics, EMI calculations
3. **Wealth Index (6)**: Component scores + composite wealth index + category
4. **Credit Scoring (3)**: Affordability, stability, credit readiness scores
5. **Risk Segmentation (2)**: Risk segment, wealth category
6. **Business Stability (2)**: Business risk level, income diversification

### Key Analytical Features:

| Feature Name | Type | Range/Values | Use Case |
|--------------|------|--------------|----------|
| `wealth_index` | float | 0-100 | Income proxy, need assessment |
| `credit_readiness_score` | float | 0-100 | Loan approval decision |
| `risk_segment` | categorical | 4 categories | Workflow routing |
| `income_expense_ratio` | float | 0-∞ | Financial health indicator |
| `loan_to_income_ratio` | float | 0-∞ | Affordability assessment |
| `emi_to_income_ratio` | float | 0-1 | Repayment capacity |
| `has_secondary_income` | binary | 0/1 | Income stability indicator |
| `business_risk_level` | categorical | Low/Med/High | Default risk proxy |

---

## 4. Data Quality Metrics

### Completeness:

| Dataset | Before Cleaning | After Cleaning | Completeness |
|---------|-----------------|----------------|--------------|
| Rural Credit | 97.7% | 99.9% | ✅ Excellent |
| Farmers | 100% | 100% | ✅ Perfect |
| Electricity | 100% | 100% | ✅ Perfect |

### Data Integrity:

✅ **No duplicate records** in any dataset
✅ **All numerical values** within valid ranges
✅ **No null values** in critical fields (loan amount, income)
✅ **Categorical consistency** maintained
✅ **Derived features** validated against business logic

---

## 5. Validation & Testing

### Statistical Validation:

1. **Wealth Index Validation**:
   - ✅ Normal distribution (slight right skew as expected)
   - ✅ Correlation with income: r = 0.68 (strong positive)
   - ✅ Correlation with loan amount: r = 0.42 (moderate positive)

2. **Income Estimation Validation**:
   - ✅ MAPE < 5% (industry standard < 10%)
   - ✅ R² > 0.90 (excellent predictive power)
   - ✅ No overfitting (train/test MAE difference < 30%)

3. **Credit Readiness Validation**:
   - ✅ Negatively correlated with dependency ratio: r = -0.54
   - ✅ Positively correlated with wealth index: r = 0.61
   - ✅ Logical distribution across risk segments

---

## 6. Key Insights & Findings

### 6.1 Demographic Insights:
- **94% beneficiaries are women** - aligns with NBCFDC's focus on women empowerment
- **53% classified as OBC/SC/ST** - target backward classes well-represented
- **79% have single income source** - risk concentration, need for diversification support

### 6.2 Economic Insights:
- **Median loan amount**: ₹8,000 - small-ticket microfinance
- **Mean income-expense ratio**: 1.82 - modest financial cushion
- **Mean wealth index**: 62.74 - most beneficiaries in middle wealth category
- **Only 0.1% qualify for fast-track** - threshold adjustment may be needed

### 6.3 Risk Insights:
- **55% are low-risk borrowers** - good news for portfolio quality
- **23% are high-risk + high-need** - require special attention/safeguards
- **Business risk**: Agricultural/livestock activities dominate high-risk category

### 6.4 Income Proxy Validation:
- **Electricity consumption is excellent income proxy** (92% importance)
- **Appliance ownership correlates strongly with wealth** (r = 0.85)
- **Can reliably estimate income within ±₹820** for verification purposes

---

## 7. Recommendations for Next Steps

### Immediate Actions:

1. **Review Risk Segment Thresholds**:
   - Only 37 beneficiaries in "Low Risk - High Need" category
   - Consider adjusting credit score threshold from 70 to 65
   - This could increase fast-track eligible population to ~500-1,000

2. **Generate Synthetic Repayment Data**:
   - **Critical Gap**: No actual repayment history in current data
   - Use Lending Club patterns + risk segments to generate realistic defaults
   - Apply domain rules: Low risk → 2-5% default rate, High risk → 15-20%

3. **Build Default Prediction Model**:
   - Train on Lending Club dataset first (has actual loan outcomes)
   - Transfer learn to rural credit dataset using common features
   - Target: AUC-ROC > 0.75

### Short-term (Next 2 Weeks):

4. **Income Verification Layer**:
   - Deploy income estimation model as API endpoint
   - Compare self-reported vs. estimated income
   - Flag discrepancies > 30% for manual review

5. **Composite Credit Score Model**:
   - Combine: Repayment behavior (60%) + Income assessment (40%)
   - Once repayment data is available/generated
   - Implement explainability with SHAP values

6. **Dashboard Development**:
   - Visualize risk segment distribution
   - Show key metrics per segment
   - Interactive filtering by demographics

### Medium-term (Weeks 3-6):

7. **Direct Digital Lending Module**:
   - Auto-approval workflow for score > threshold
   - Integration with document collection system
   - Same-day disbursement for top 10% scorers

8. **Periodic Re-scoring Framework**:
   - Event-triggered re-scoring (new data added)
   - Scheduled monthly batch updates
   - Track score changes over time

9. **Model Monitoring & Validation**:
   - Track actual defaults vs. predicted
   - Monitor feature drift
   - A/B test score thresholds

---

## 8. Technical Artifacts Generated

### Datasets:
```
data/processed/
├── rural_credit_cleaned.csv           (7.9 MB, 39,995 × 29)
├── rural_credit_enriched.csv          (15 MB, 39,995 × 42) ⭐ PRIMARY
├── farmers_transactions_long.csv      (1.7 MB, 66,300 × 4)
├── farmers_features.csv               (146 KB, 1,275 × 9)
├── electricity_bills_cleaned.csv      (6.4 MB, 45,345 × 17)
└── feature_list.csv                   (1.4 KB, feature documentation)
```

### Models:
```
models/
├── income_estimator_model.pkl         (40 MB, RandomForest model)
└── income_estimator_scaler.pkl        (1.4 KB, StandardScaler)
```

### Code:
```
src/
├── data_analysis.py                   (Initial EDA script)
├── data_cleaning.py                   (Cleaning pipeline)
└── feature_engineering.py             (Feature engineering pipeline)
```

### Documentation:
```
reports/
├── DATA_ANALYSIS_REPORT.md            (Initial data exploration)
├── CLEANING_AND_FEATURES_REPORT.md    (This document)
└── data_summary.csv                   (Dataset comparison table)
```

---

## 9. Success Metrics - Current Status

| Metric | Target | Current Status | Notes |
|--------|--------|----------------|-------|
| **Data Completeness** | > 95% | 99.9% | ✅ Exceeded |
| **Feature Count** | > 30 | 42 | ✅ Exceeded |
| **Income Estimation MAPE** | < 20% | 3.88% | ✅ Excellent |
| **Model R²** | > 0.70 | 0.917 | ✅ Excellent |
| **Risk Segmentation** | 4 categories | 4 categories | ✅ Complete |
| **Processing Time Reduction** | 50% | TBD | ⏳ Pending model deployment |
| **Same-day Sanction Rate** | 60% | TBD | ⏳ Pending scoring implementation |

---

## 10. Conclusion

The data cleaning and feature engineering pipeline has successfully transformed raw datasets into a rich, analysis-ready dataset with 42 engineered features. Key achievements:

✅ **Data Quality**: 99.9% completeness, all outliers handled
✅ **Feature Richness**: Comprehensive wealth index, credit readiness scores, risk segments
✅ **Income Proxy**: Highly accurate income estimation model (96% accuracy)
✅ **Risk Framework**: 4-segment classification for targeted lending
✅ **Reproducibility**: Fully automated pipelines, saved models

**Next Critical Step**: Generate/obtain repayment history data to build the complete composite credit scoring model combining repayment behavior (60%) + income assessment (40%).

The foundation is now in place to build a production-ready credit scoring system that can:
- Reduce processing time by 50%+
- Enable same-day sanctions for eligible beneficiaries
- Ensure loans reach genuine low-income, creditworthy individuals
- Maintain transparent, explainable scoring methodology

---

**Generated**: October 13, 2025
**Pipeline Runtime**: ~3 minutes total
**Primary Contact**: Credit Scoring System Development Team
