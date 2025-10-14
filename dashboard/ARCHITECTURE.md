# Dashboard Architecture

## Frontend Structure

```
dashboard/frontend/src/
├── components/
│   ├── common/              # Reusable UI components
│   │   ├── MetricCard.jsx              ✅ KPI display card
│   │   ├── LoadingSpinner.jsx          ✅ Loading state
│   │   ├── ErrorMessage.jsx            ✅ Error display
│   │   ├── CreditScoreBadge.jsx        ✅ Color-coded credit score
│   │   ├── RiskSegmentBadge.jsx        ✅ Risk segment badges
│   │   ├── Navigation.jsx              ✅ Top navigation bar
│   │   └── index.js                    ✅ Exports
│   │
│   ├── charts/              # Chart components (Recharts)
│   │   └── [To be created per page]
│   │
│   ├── beneficiaries/       # Beneficiary-specific components
│   │   └── [Tables, filters, etc.]
│   │
│   └── analytics/           # Analytics components
│       └── [Various visualizations]
│
├── pages/
│   ├── Overview/            # Page 1: Overview Dashboard
│   │   └── OverviewPage.jsx            ✅ Placeholder
│   │
│   ├── Beneficiaries/       # Page 2: Beneficiaries List
│   │   └── BeneficiariesPage.jsx       ✅ Placeholder
│   │
│   ├── BeneficiaryDetail/   # Page 3: Individual Detail
│   │   └── BeneficiaryDetailPage.jsx   ✅ Placeholder
│   │
│   ├── Analytics/           # Page 4: Analytics Dashboard
│   │   └── AnalyticsPage.jsx           ✅ Placeholder
│   │
│   └── ModelInsights/       # Page 5: Model Performance
│       └── ModelInsightsPage.jsx       ✅ Placeholder
│
├── services/
│   └── api.js               # ✅ All API calls centralized
│
├── hooks/                   # Custom React hooks
│   └── [useData, useFilters, etc.]
│
├── utils/
│   └── theme.js             # ✅ Theme configuration (already exists)
│
└── App.jsx                  # ✅ Main app with routing

```

## Backend Structure (Existing)

```
dashboard/backend/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── routes.py            # API routes
│   └── services.py          # Business logic
│
├── config/
│   └── config.py            # Configuration
│
├── venv/                    # Virtual environment
│
└── run.py                   # Entry point (Port 5010)
```

## What's Been Built

### ✅ Frontend Infrastructure
1. **Routing Setup** - React Router with 5 pages
2. **Navigation Bar** - Top nav with theme toggle
3. **API Service Layer** - Centralized API calls
4. **Common Components:**
   - MetricCard - For displaying KPIs
   - LoadingSpinner - Loading states
   - ErrorMessage - Error handling
   - CreditScoreBadge - Color-coded scores (300-850)
   - RiskSegmentBadge - Risk level indicators
5. **Page Placeholders** - All 5 pages created

### ⏳ Next Steps - Build Pages One by One

#### Phase 1: Backend Data Integration
- Update backend services.py to load CSV data
- Implement existing API endpoints with real data
- Add new analytics endpoints

#### Phase 2: Overview Dashboard (Page 1)
- Key metrics cards
- Credit score distribution chart
- Risk segment pie chart
- Loan status breakdown

#### Phase 3: Beneficiaries List (Page 2)
- Data table with pagination
- Search and filters
- Export functionality

#### Phase 4: Beneficiary Detail (Page 3)
- Personal/financial info
- Credit scores and predictions
- SHAP explanations
- Recommendations

#### Phase 5: Analytics Dashboard (Page 4)
- Multiple visualizations
- Income/business analysis
- Geographic breakdown

#### Phase 6: Model Insights (Page 5)
- Performance metrics
- Feature importance
- SHAP global analysis

## Technology Stack

**Frontend:**
- React 18.2.0
- Material-UI 5.15.0
- React Router 6.20.0
- Recharts 2.10.3 (for charts)
- Axios 1.6.2 (for API calls)

**Backend:**
- Flask 3.0.0
- Python 3.10
- pandas, numpy
- joblib (for model loading)

**Model:**
- XGBoost 3.0.5
- SHAP 0.48.0
- scikit-learn 1.7.2

## API Endpoints Implemented

✅ Existing (need data integration):
- GET /health
- GET /api/v1/stats
- GET /api/v1/risk-segments
- GET /api/v1/beneficiaries
- GET /api/v1/beneficiaries/<id>
- POST /api/v1/score

⏳ To be added:
- GET /api/v1/analytics/credit-distribution
- GET /api/v1/analytics/city-analysis
- GET /api/v1/analytics/business-analysis
- GET /api/v1/analytics/correlation
- GET /api/v1/model/performance
- GET /api/v1/model/feature-importance
- GET /api/v1/shap/<id>
- GET /api/v1/risk/portfolio-risk
- POST /api/v1/simulate

## Development Workflow

1. **Backend First:** Update services.py with data loading
2. **Test API:** Verify endpoints return data
3. **Build Page:** Create page components
4. **Integrate:** Connect frontend to backend
5. **Test:** Verify functionality
6. **Move to Next Page**

## Running the Dashboard

### Backend:
```bash
cd dashboard/backend
source venv/bin/activate
python run.py
# Runs on http://localhost:5010
```

### Frontend:
```bash
cd dashboard/frontend
npm run dev
# Runs on http://localhost:3000
```

## Notes

- **Modular Design:** Each page is self-contained
- **Reusable Components:** Common components in /components/common
- **API Abstraction:** All API calls in services/api.js
- **Theme Support:** Already configured (light/dark/nbcfdc)
- **Responsive:** Material-UI Grid system for responsiveness
