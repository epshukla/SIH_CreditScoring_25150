# Credit Scoring System for NBCFDC

**Beneficiary Credit Scoring with Income Verification Layer for Direct Digital Lending**

---

## Project Overview

This is a comprehensive AI/ML-based credit scoring system built for the National Backward Classes Finance & Development Corporation (NBCFDC) to enable direct digital lending with income verification.

### Key Features

✅ **Data Processing Pipeline**: Automated cleaning and feature engineering
✅ **Wealth Index Calculation**: 0-100 scale composite wealth scoring
✅ **Income Estimation Model**: 91.7% R² accuracy using electricity consumption
✅ **Credit Readiness Scoring**: Multi-factor composite credit assessment
✅ **Risk Segmentation**: 4-category beneficiary classification
✅ **Synthetic Repayment Data**: Realistic default patterns (10.48% default rate)
✅ **Flask REST API**: Backend with scoring endpoints
✅ **React Dashboard**: Modern UI with customizable themes

---

## Project Structure

```
CreditPredictor/
├── backend/                    # Flask API
│   ├── app/
│   │   ├── __init__.py        # App factory
│   │   ├── routes.py          # API endpoints
│   │   └── services.py        # Business logic
│   ├── config/
│   │   └── config.py          # Configuration
│   ├── requirements.txt       # Python dependencies
│   └── run.py                 # Entry point
│
├── frontend/                   # React Dashboard
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/
│   │   │   └── Dashboard.jsx  # Main dashboard
│   │   ├── utils/
│   │   │   └── theme.js       # ⭐ Customizable theme config
│   │   ├── App.jsx            # Main app
│   │   └── main.jsx           # Entry point
│   ├── index.html
│   ├── package.json
│   └── vite.config.js         # Vite configuration
│
├── data/
│   ├── raw/                    # Original datasets
│   └── processed/              # Cleaned & enriched data
│       ├── rural_credit_enriched.csv            (42 features)
│       └── rural_credit_with_repayment.csv      (54 features) ⭐
│
├── models/                     # Trained ML models
│   ├── income_estimator_model.pkl
│   └── income_estimator_scaler.pkl
│
├── src/                        # Python scripts
│   ├── data_analysis.py
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   └── generate_repayment_data.py
│
├── notebooks/                  # Jupyter notebooks
│   └── 01_data_exploration.ipynb
│
└── reports/                    # Documentation
    ├── DATA_ANALYSIS_REPORT.md
    └── CLEANING_AND_FEATURES_REPORT.md
```

---

## Quick Start

### 1. Backend Setup (Flask)

```bash
# Navigate to backend
cd backend

# Install dependencies (in virtual environment)
pip install -r requirements.txt

# Run Flask server
python run.py
```

Backend will run on: **http://localhost:5000**

### 2. Frontend Setup (React)

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will run on: **http://localhost:3000**

---

## API Endpoints

Base URL: `http://localhost:5000/api/v1`

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/stats` | GET | Overall statistics |
| `/risk-segments` | GET | Risk segment distribution |
| `/score` | POST | Calculate credit score |
| `/beneficiaries` | GET | List beneficiaries (paginated) |
| `/beneficiaries/<id>` | GET | Get beneficiary details |

### Example API Call

```bash
# Get overall stats
curl http://localhost:5000/api/v1/stats

# Get risk segments
curl http://localhost:5000/api/v1/risk-segments

# Get beneficiaries (page 1, 20 per page)
curl "http://localhost:5000/api/v1/beneficiaries?page=1&per_page=20"
```

---

## Theme Customization

The dashboard uses a **fully customizable theme system** located in:

```javascript
frontend/src/utils/theme.js
```

### Available Themes

1. **Light Theme** (default)
2. **Dark Theme**
3. **NBCFDC Theme** (government/professional style)

### How to Switch Themes

**Option 1: Change default theme**
```javascript
// In frontend/src/App.jsx
const [currentTheme, setCurrentTheme] = useState('light'); // Change to 'dark' or 'nbcfdc'
```

**Option 2: Add custom theme**
```javascript
// In frontend/src/utils/theme.js
export const customTheme = {
  palette: {
    mode: 'light',
    primary: {
      main: '#your-color',
    },
    // ... customize colors
  },
};
```

### Theme Properties You Can Customize

- **Colors**: primary, secondary, success, warning, error, info
- **Typography**: fontFamily, fontSize, fontWeight
- **Spacing**: padding, margins
- **Borders**: borderRadius
- **Shadows**: elevation levels

---

## Data Pipeline

### Step 1: Data Acquisition ✅

Downloaded 4 datasets from Kaggle:
- Rural Credit Data (40,000 beneficiaries)
- Farmers Microfinance (1,275 farmers)
- Electricity Bills (45,345 households)
- Lending Club (2.2M+ loans)

### Step 2: Data Cleaning ✅

```bash
python src/data_cleaning.py
```

**Output**: `data/processed/rural_credit_cleaned.csv` (39,995 records)

**Cleaning Operations**:
- Removed age outliers (5 records)
- Standardized city names (767 unique cities)
- Imputed missing values (categorical: 'Unknown', numerical: median)
- Capped income/expense outliers (IQR method)
- Added 8 derived features

### Step 3: Feature Engineering ✅

```bash
python src/feature_engineering.py
```

**Output**: `data/processed/rural_credit_enriched.csv` (42 features)

**Key Features Created**:
1. **Wealth Index** (0-100): Housing + Economic + Dependency scores
2. **Income Estimation Model**: Random Forest (R² = 0.917, MAPE = 3.88%)
3. **Credit Readiness Score** (0-100): Affordability + Stability + Wealth
4. **Risk Segments**: 4 categories for targeted lending

### Step 4: Generate Repayment Data ✅

```bash
python src/generate_repayment_data.py
```

**Output**: `data/processed/rural_credit_with_repayment.csv` (54 features)

**Synthetic Data Generated**:
- Loan status (Fully Paid, Current, Charged Off, Default)
- Default indicators (10.48% default rate)
- Payment history (DPD, late payments, completion rate)
- Delinquency features (2-year history, public records)

---

## Dataset Summary

### Final Dataset: `rural_credit_with_repayment.csv`

| Metric | Value |
|--------|-------|
| **Total Records** | 39,995 |
| **Total Features** | 54 |
| **Default Rate** | 10.48% |
| **File Size** | ~16 MB |

### Feature Categories

1. **Demographics** (8): Age, gender, location, social class
2. **Economic** (6): Income, expenses, ratios
3. **Household** (7): Home ownership, amenities, dependents
4. **Loan Details** (5): Amount, tenure, installments, purpose
5. **Wealth & Scoring** (8): Wealth index, credit readiness, risk segment
6. **Repayment Behavior** (12): Status, DPD, late payments, completion rate
7. **Delinquency** (4): 2-year delinquencies, public records, utilization
8. **Time Features** (2): Loan issue year, months since last payment

---

## Risk Segmentation Results

| Risk Segment | Count | % | Default Rate |
|--------------|-------|---|--------------|
| **Low Risk - Low Need** | 22,075 | 55.2% | 4.3% |
| **High Risk - High Need** | 9,123 | 22.8% | 23.4% |
| **High Risk - Low Need** | 8,760 | 21.9% | 12.63% |
| **Low Risk - High Need** | 37 | 0.1% | 0.0% |

### Lending Recommendations

- **Low Risk - High Need (37)**: ⚡ **Auto-approve (Priority fast-track)**
- **Low Risk - Low Need (22,075)**: ✅ Standard processing
- **High Risk - High Need (9,123)**: ⚠️ Manual review with safeguards
- **High Risk - Low Need (8,760)**: ❌ Defer/Reject

---

## Model Performance

### Income Estimation Model

| Metric | Value | Status |
|--------|-------|--------|
| **R² Score** | 0.9174 | ✅ Excellent |
| **MAE** | ₹820.48 | ✅ Good |
| **RMSE** | ₹1,030.33 | ✅ Good |
| **MAPE** | 3.88% | ✅ Excellent (<10%) |

**Top Predictors**:
1. Electricity Bill (92.1%)
2. Appliance Wealth Score (5.2%)
3. Consumption per Appliance (0.6%)

---

## Next Steps (In Progress)

### Immediate Tasks

1. **Build Credit Scoring Model** 🔄
   - Train XGBoost classifier on repayment data
   - Target: AUC-ROC > 0.75
   - Implement SHAP explainability

2. **Complete Dashboard** 🔄
   - Add data visualization components
   - Risk segment charts (pie/bar charts)
   - Beneficiary listing with filters
   - Individual beneficiary detail pages

3. **Model Integration** 📋
   - Load trained model into Flask service
   - Real-time scoring API
   - Batch scoring capability

### Short-term (Weeks 1-2)

4. **Dashboard Features**
   - Statistics cards (total beneficiaries, avg scores, portfolio value)
   - Interactive charts (Recharts integration)
   - Export functionality (CSV, PDF reports)
   - Search and filter capabilities

5. **API Enhancements**
   - Authentication/authorization
   - Rate limiting
   - Input validation
   - Error handling

### Medium-term (Weeks 3-4)

6. **Production Readiness**
   - Model versioning with MLflow
   - Monitoring dashboard
   - A/B testing framework
   - Performance optimization

7. **Advanced Features**
   - Periodic re-scoring pipeline
   - Event-triggered updates
   - Historical trend analysis
   - Batch processing for large datasets

---

## Technical Stack

### Backend
- **Framework**: Flask 3.0.0
- **ML Libraries**: scikit-learn, XGBoost, pandas, numpy
- **Model Serialization**: joblib
- **API**: RESTful with Flask-CORS

### Frontend
- **Framework**: React 18.2.0
- **UI Library**: Material-UI (MUI) 5.15.0
- **Charts**: Recharts 2.10.3
- **Routing**: React Router 6.20.0
- **HTTP Client**: Axios 1.6.2
- **Build Tool**: Vite 5.0.8

### Data & ML
- **Data Processing**: pandas, numpy
- **ML Models**: RandomForest, XGBoost (planned)
- **Explainability**: SHAP (planned)
- **Model Management**: joblib, MLflow (planned)

---

##Development Workflow

### Run Full Pipeline

```bash
# 1. Data Cleaning
python src/data_cleaning.py

# 2. Feature Engineering
python src/feature_engineering.py

# 3. Generate Repayment Data
python src/generate_repayment_data.py

# 4. Train Model (TODO)
python src/train_credit_model.py

# 5. Start Backend
cd backend && python run.py

# 6. Start Frontend (in new terminal)
cd frontend && npm run dev
```

---

## Configuration

### Backend Configuration

Edit `backend/config/config.py` to change:
- API version and prefix
- Data paths
- Model version
- Secret keys (for production)

### Frontend Configuration

Edit `frontend/vite.config.js` to change:
- Port (default: 3000)
- Proxy settings
- Build options

---

## Testing

### Backend Tests (Coming Soon)
```bash
pytest backend/tests/
```

### Frontend Tests (Coming Soon)
```bash
cd frontend && npm test
```

---

## Deployment

### Docker Deployment (Planned)

```bash
# Build containers
docker-compose build

# Run services
docker-compose up
```

### Production Checklist

- [ ] Set SECRET_KEY environment variable
- [ ] Configure production database
- [ ] Enable HTTPS
- [ ] Set up logging and monitoring
- [ ] Configure CORS for production domain
- [ ] Optimize build for production
- [ ] Set up CI/CD pipeline

---

## Documentation

Comprehensive reports available in `reports/`:

1. **DATA_ANALYSIS_REPORT.md**: Initial data exploration with schemas
2. **CLEANING_AND_FEATURES_REPORT.md**: Detailed cleaning & feature engineering

---

## Contributing

This project was developed for the SIH 2025 hackathon (Problem ID: 25150).

---

## License

This project is developed for NBCFDC under the Ministry of Social Justice & Empowerment.

---

## Contact

**Project**: Credit Scoring System for Direct Digital Lending
**Organization**: NBCFDC
**Ministry**: Social Justice & Empowerment

---

**Last Updated**: October 13, 2025
**Status**: ✅ Infrastructure Complete | 🔄 Model Training In Progress
