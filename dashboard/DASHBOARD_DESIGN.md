# NBCFDC Credit Scoring Dashboard - Design Document

## Overview
A comprehensive dashboard for visualizing credit scoring analytics, beneficiary profiles, risk segmentation, and model insights for NBCFDC rural credit program.

---

## 1. Dashboard Pages/Sections

### 🏠 **A. Overview/Home Dashboard**
**Purpose:** High-level summary of the entire portfolio

**Key Metrics (Top Cards):**
- Total Beneficiaries: 39,995
- Active Loans: Count of "Current" status
- Total Loan Amount: Sum of all loans
- Average Credit Score: 722
- Default Rate: 10.48%
- Portfolio at Risk: Sum of loans with default_probability > 0.15

**Visualizations:**
1. **Credit Score Distribution** (Histogram)
   - X-axis: Credit score ranges (300-850)
   - Y-axis: Count of beneficiaries
   - Color-coded by credit category (Poor, Fair, Good, Very Good, Exceptional)

2. **Risk Segment Distribution** (Pie/Donut Chart)
   - Low Risk - High Need
   - Low Risk - Low Need
   - High Risk - High Need
   - High Risk - Low Need
   - Show count and percentage

3. **Default Rate Trend** (Line Chart)
   - X-axis: Loan issue year (2018-2023)
   - Y-axis: Default rate (%)
   - Compare default rate across years

4. **Credit Category Breakdown** (Bar Chart)
   - Categories: Poor, Fair, Good, Very Good, Exceptional
   - Show count and percentage
   - Color-coded

5. **Loan Status Overview** (Stacked Bar Chart)
   - Statuses: Current, Fully Paid, Default
   - Group by risk segment

---

### 👥 **B. Beneficiaries List/Search**
**Purpose:** Search, filter, and view individual beneficiaries

**Features:**
1. **Search Bar**
   - Search by ID, name, city
   - Real-time filtering

2. **Filters (Sidebar/Dropdown):**
   - Credit Score Range (slider: 300-850)
   - Credit Category (multi-select)
   - Risk Segment (multi-select)
   - Loan Status (multi-select)
   - Gender (M/F)
   - City (dropdown)
   - Social Class (dropdown)
   - Business Type (dropdown)
   - Default Probability Range (slider: 0-1)

3. **Beneficiary Table (Paginated):**
   Columns:
   - ID
   - Age
   - Sex
   - City
   - Credit Score (with color badge)
   - Credit Category
   - Risk Segment
   - Loan Amount
   - Loan Status
   - Default Probability (%)
   - Actions: "View Details" button

4. **Sorting:**
   - Sort by any column (asc/desc)
   - Default: Sort by credit score descending

5. **Export:**
   - Export filtered results to CSV
   - Download full dataset

---

### 📊 **C. Beneficiary Detail Page**
**Purpose:** Deep dive into individual beneficiary profile

**Layout: Two-Column**

**Left Column - Personal & Financial Info:**

1. **Personal Information Card:**
   - ID, Age, Sex
   - City, Social Class
   - Primary Business, Secondary Business
   - Income Diversification status

2. **Financial Summary Card:**
   - Annual Income
   - Monthly Income
   - Monthly Expenses
   - Income-Expense Ratio
   - Has Secondary Income?

3. **Household Information Card:**
   - Total Dependents (Old + Young)
   - Dependency Ratio
   - Home Ownership
   - House Type
   - House Area
   - Occupants Count
   - Sanitary/Water Availability

4. **Loan Details Card:**
   - Loan Amount
   - Loan Purpose
   - Loan Tenure (months)
   - Number of Installments
   - Estimated EMI
   - EMI-to-Income Ratio
   - Loan Issue Year

5. **Repayment History Card:**
   - Loan Status (badge)
   - Payment Completion Rate (%)
   - Installments Paid
   - Days Past Due
   - Number of Late Payments
   - Months Since Last Payment
   - Delinquencies (2 years)
   - Public Records
   - Revolving Utilization (%)

**Right Column - Scores & Risk Analysis:**

1. **Credit Score Card (Large, Prominent):**
   - Credit Score: 707 (big number with gauge/speedometer)
   - Credit Category: "Good" (colored badge)
   - Score color: Green (>740), Yellow (670-739), Orange (580-669), Red (<580)
   - Approval Likelihood text

2. **Default Prediction Card:**
   - Default Probability: 10.4% (with progress bar)
   - Risk Level indicator
   - Confidence level

3. **Wealth & Readiness Scores Card:**
   - Wealth Index (0-100 gauge)
   - Wealth Category
   - Credit Readiness Score (0-100 gauge)
   - Housing Score
   - Economic Score
   - Dependency Score
   - Affordability Score
   - Stability Score

4. **Risk Segment Card:**
   - Risk Segment (badge with color)
   - Business Risk Level
   - Explanation of segment

5. **SHAP Explanation Card:**
   - Top 10 features affecting this prediction
   - Waterfall chart showing:
     - Base value (average prediction)
     - How each feature pushes score up/down
     - Final prediction
   - Feature contributions (bar chart)
   - Color: Red (increases default risk), Blue (decreases default risk)

6. **Recommendations Card:**
   - Based on scores, suggest:
     - Loan approval/rejection
     - Recommended loan amount
     - Suggested improvements for beneficiary

---

### 📈 **D. Analytics Dashboard**
**Purpose:** Advanced analytics and insights

**Visualizations:**

1. **Credit Score vs Default Rate** (Scatter Plot)
   - X-axis: Credit Score
   - Y-axis: Default Probability
   - Color by Risk Segment
   - Show correlation

2. **Income Distribution** (Histogram)
   - Annual income ranges
   - Overlay: Default vs Non-default

3. **Loan Amount vs Default Rate** (Scatter/Box Plot)
   - Analyze if higher loans = higher default
   - Group by loan amount ranges

4. **Geographic Analysis** (Bar Chart - Top 20 Cities)
   - X-axis: City
   - Y-axis: Count of beneficiaries
   - Color by average credit score
   - Tooltip: Default rate per city

5. **Business Type Analysis** (Grouped Bar Chart)
   - Primary business types
   - Compare: Avg credit score, Default rate, Loan amount

6. **Age Distribution** (Histogram)
   - Age ranges
   - Color by default status

7. **Gender Analysis** (Comparison Cards)
   - Male vs Female:
     - Count
     - Avg Credit Score
     - Default Rate
     - Avg Loan Amount

8. **Wealth Index Distribution** (Box Plot)
   - By Risk Segment
   - Show median, quartiles, outliers

9. **Repayment Performance** (Line Chart)
   - X-axis: Number of installments
   - Y-axis: Payment completion rate
   - Group by risk segment

10. **Correlation Heatmap**
    - Show correlations between key features:
      - Income, Loan Amount, Credit Score
      - Default Probability, Wealth Index
      - EMI Ratio, Dependency Ratio

---

### 🤖 **E. Model Insights Dashboard**
**Purpose:** Understand model performance and feature importance

**Sections:**

1. **Model Performance Card:**
   - Display from model_performance.json:
     - Accuracy: 100%
     - Precision: 100%
     - Recall: 100%
     - F1-Score: 1.0000
     - AUC-ROC: 1.0000

2. **Confusion Matrix** (Heatmap)
   - Visual representation of TP, TN, FP, FN
   - Annotations with counts

3. **ROC Curve**
   - Plot True Positive Rate vs False Positive Rate
   - Show AUC score

4. **Feature Importance** (Bar Chart - Top 20)
   - Features ranked by importance
   - Values from XGBoost feature_importances_

5. **SHAP Global Feature Importance**
   - Bar chart: Mean absolute SHAP values
   - Shows which features most impact predictions across all data

6. **SHAP Summary Plot**
   - Beeswarm plot showing:
     - Feature on Y-axis
     - SHAP value on X-axis
     - Color: Feature value (high/low)
   - See how features affect predictions

7. **Model Metadata Card:**
   - Model Type: XGBoost
   - Training Date
   - Number of Features: 49
   - Training Samples: 31,996
   - Test Samples: 7,999
   - Default Rate: 10.48%

8. **Credit Score Conversion Info:**
   - Formula explanation
   - Example conversions
   - Score distribution stats

---

### 🎯 **F. Credit Score Simulator (Interactive Tool)**
**Purpose:** What-if analysis for beneficiaries

**Features:**
1. **Input Form:**
   - Select existing beneficiary OR enter new data
   - Editable fields:
     - Age
     - Income
     - Loan Amount
     - Dependents
     - Business Type
     - House Type
     - Etc.

2. **Live Prediction:**
   - As user changes values, show:
     - Updated Credit Score
     - Default Probability
     - Risk Segment
     - SHAP explanation

3. **Scenario Comparison:**
   - Save multiple scenarios
   - Compare side-by-side
   - Show "What needs to change to improve score?"

4. **Improvement Suggestions:**
   - If score is low, show:
     - "Increase income by ₹X to reach 'Good' category"
     - "Reduce dependents or increase income"
     - "Pay off existing debts"

---

### 📋 **G. Risk Management Dashboard**
**Purpose:** For loan officers and managers

**Key Sections:**

1. **Portfolio Risk Summary:**
   - Total Portfolio Value
   - Amount at Risk (default_prob > 0.15)
   - Expected Loss (sum of: loan_amount × default_probability)
   - High-Risk Beneficiaries Count (score < 580)

2. **Risk Segment Analysis:**
   - Table with segments:
     - Count
     - Total Loan Amount
     - Avg Credit Score
     - Avg Default Probability
     - Expected Loss

3. **Watch List** (High-Risk Table)
   - Beneficiaries with:
     - Credit Score < 600
     - Default Probability > 20%
     - Days Past Due > 30
   - Sortable, filterable
   - Actions: Send reminder, restructure loan

4. **Default Trends:**
   - Monthly default rate over time
   - Predict future defaults based on current trends

5. **Approval Queue:**
   - New loan applications (mock data)
   - Show recommended action: Approve/Reject/Review
   - Based on credit score threshold

---

## 2. Dashboard Layout & Navigation

### Top Navigation Bar:
- Logo: NBCFDC
- Pages: Overview | Beneficiaries | Analytics | Model Insights | Risk Management | Simulator
- Right side:
  - Theme Toggle (Light/Dark/NBCFDC)
  - User Profile/Settings
  - Help/Documentation

### Sidebar (Optional for Filters):
- Can be collapsible
- Used in Beneficiaries and Analytics pages

---

## 3. Design Components & UI Elements

### Color Scheme (Customizable via theme.js):

**Credit Score Colors:**
- Exceptional (800-850): Dark Green (#1B5E20)
- Very Good (740-799): Green (#4CAF50)
- Good (670-739): Light Green/Yellow (#8BC34A)
- Fair (580-669): Orange (#FF9800)
- Poor (300-579): Red (#F44336)

**Risk Segment Colors:**
- Low Risk - High Need: Blue (#2196F3)
- Low Risk - Low Need: Light Blue (#03A9F4)
- High Risk - High Need: Dark Red (#D32F2F)
- High Risk - Low Need: Orange (#FF5722)

**Loan Status Colors:**
- Current: Blue
- Fully Paid: Green
- Default: Red

### Chart Library:
- **Recommended:** Recharts (React-friendly, responsive)
- **Alternative:** Chart.js, D3.js, Plotly

### UI Component Library:
- Material-UI (already integrated)
- Use: Cards, Tables, Chips, Badges, Progress Bars, Gauges

---

## 4. Data Flow & API Integration

### Backend API Endpoints Needed:

#### Existing (dashboard/backend/app/routes.py):
1. `GET /api/v1/stats` - Overall statistics
2. `GET /api/v1/risk-segments` - Risk segment data
3. `GET /api/v1/beneficiaries` - List with pagination/filters
4. `GET /api/v1/beneficiaries/<id>` - Individual details
5. `POST /api/v1/score` - Calculate credit score for new data

#### Additional Endpoints to Add:
6. `GET /api/v1/analytics/credit-distribution` - Credit score histogram
7. `GET /api/v1/analytics/city-analysis` - Geographic analysis
8. `GET /api/v1/analytics/business-analysis` - Business type stats
9. `GET /api/v1/analytics/correlation` - Correlation matrix
10. `GET /api/v1/model/performance` - Model metrics
11. `GET /api/v1/model/feature-importance` - Feature importance
12. `GET /api/v1/shap/<id>` - SHAP explanation for beneficiary
13. `GET /api/v1/risk/watchlist` - High-risk beneficiaries
14. `GET /api/v1/risk/portfolio-risk` - Portfolio risk metrics
15. `POST /api/v1/simulate` - Run what-if scenario

---

## 5. Responsive Design

### Desktop (>1200px):
- Full multi-column layouts
- Large charts
- Sidebar filters visible

### Tablet (768px - 1200px):
- Two-column layouts collapse to stacked
- Sidebar becomes collapsible drawer
- Charts resize responsively

### Mobile (<768px):
- Single column layout
- Cards stack vertically
- Tables become scrollable or card-based
- Bottom navigation instead of top nav

---

## 6. Performance Considerations

1. **Pagination:**
   - Beneficiary list: 20 per page
   - Load more on scroll or page buttons

2. **Data Caching:**
   - Cache API responses (1-5 minutes)
   - Use React Query or SWR for state management

3. **Lazy Loading:**
   - Load charts only when visible
   - Lazy load SHAP plots

4. **Data Aggregation:**
   - Pre-compute analytics in backend
   - Don't send full 40k records to frontend

---

## 7. Priority Implementation Order

### Phase 1 (Core Features):
1. Overview Dashboard with key metrics
2. Beneficiaries List with search/filter
3. Beneficiary Detail Page
4. Basic Analytics (credit distribution, risk segments)

### Phase 2 (Advanced):
5. Model Insights Dashboard
6. SHAP Integration
7. Risk Management Dashboard
8. Advanced Analytics

### Phase 3 (Interactive):
9. Credit Score Simulator
10. What-if Analysis
11. Export/Reporting Features

---

## 8. Sample Wireframe Structure

```
┌─────────────────────────────────────────────────────────────┐
│  NBCFDC Logo    [Overview] [Beneficiaries] [Analytics] ...  │  <- Top Nav
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Total   │  │  Active  │  │   Avg    │  │ Default  │   │  <- Metric Cards
│  │ Benefi.  │  │  Loans   │  │  Credit  │  │   Rate   │   │
│  │  39,995  │  │  25,430  │  │   Score  │  │  10.48%  │   │
│  └──────────┘  └──────────┘  │   722    │  └──────────┘   │
│                                └──────────┘                  │
│                                                               │
│  ┌───────────────────────────┐  ┌─────────────────────────┐│
│  │                           │  │                         ││
│  │  Credit Score             │  │  Risk Segment           ││
│  │  Distribution             │  │  Distribution           ││
│  │  (Histogram)              │  │  (Pie Chart)            ││
│  │                           │  │                         ││
│  └───────────────────────────┘  └─────────────────────────┘│
│                                                               │
│  ┌─────────────────────────────────────────────────────────┐│
│  │                                                           ││
│  │  Default Rate Trend by Year                              ││
│  │  (Line Chart)                                             ││
│  │                                                           ││
│  └─────────────────────────────────────────────────────────┘│
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 9. User Roles & Permissions (Future)

### Role 1: Loan Officer
- View beneficiaries
- Search/filter
- View credit scores
- Generate reports

### Role 2: Manager
- All Loan Officer permissions
- Risk management dashboard
- Portfolio analytics
- Approval decisions

### Role 3: Admin
- All permissions
- Model management
- User management
- System settings

---

## 10. Additional Features (Nice to Have)

1. **Notifications:**
   - Alert when high-risk beneficiaries detected
   - Notify when model needs retraining

2. **Reports:**
   - Generate PDF reports
   - Scheduled email reports

3. **Comparison Tool:**
   - Compare 2-3 beneficiaries side-by-side

4. **Time-based Analysis:**
   - Filter by date ranges
   - Trend analysis over time

5. **Dark Mode:**
   - Already planned with theme.js

6. **Multi-language Support:**
   - English, Hindi

---

## Summary

This dashboard design provides:
- ✅ Comprehensive portfolio overview
- ✅ Individual beneficiary deep-dive
- ✅ Advanced analytics and insights
- ✅ Model transparency with SHAP
- ✅ Risk management tools
- ✅ Interactive what-if simulator
- ✅ Responsive, modern UI
- ✅ Customizable themes

**Next Steps:**
1. Review and approve this design
2. Prioritize features for Phase 1
3. Update backend API with required endpoints
4. Build frontend components page by page
5. Integrate with real data

Would you like me to start implementing Phase 1, or would you like to modify/add any features to this design?
