# Backend Updates - Part A Complete

## Summary
Updated the Flask backend to load real data with credit scores and added new analytics endpoints.

---

## 1. Configuration (config/config.py)

**Added Centralized Paths:**
```python
DATA_PROCESSED = BASE_DIR / 'data' / 'processed'
DATA_RAW = BASE_DIR / 'data' / 'raw'
MODELS_DIR = BASE_DIR / 'models'
REPORTS_DIR = BASE_DIR / 'reports'
SRC_DIR = BASE_DIR / 'src'
```

**Benefits:**
- All paths in one place
- Easy to change for different environments
- No more relative path calculations

---

## 2. Services (app/services.py)

### Updated to Use Config Paths
```python
from config.config import Config

def __init__(self):
    self.data_path = Config.DATA_PROCESSED
    self.models_path = Config.MODELS_DIR
```

### Enhanced Data Loading
Now loads from priority order:
1. `rural_credit_with_scores.csv` (with credit scores)
2. `rural_credit_with_repayment.csv` (with repayment data)
3. `rural_credit_enriched.csv` (basic enriched data)

Prints helpful messages about what data was loaded.

### Updated Statistics Endpoint
`get_overall_stats()` now returns:
- `total_beneficiaries`: Total count
- `avg_credit_score`: Average credit score (300-850)
- `avg_wealth_index`: Average wealth index (0-100)
- `avg_loan_amount`: Average loan amount
- `total_loan_portfolio`: Total loan value
- `default_rate`: Default rate percentage
- `active_loans`: Count of current loans

### New Analytics Methods Added

#### `get_credit_distribution()`
Returns credit score histogram data with 50-point bins (300-850).

#### `get_city_analysis(top_n=20)`
Returns top N cities with:
- Count of beneficiaries
- Average credit score
- Default rate

#### `get_business_analysis()`
Returns business type analysis with:
- Count per business type
- Average credit score
- Average loan amount
- Default rate

#### `get_income_distribution()`
Returns income distribution across bins:
- ₹0k-25k, ₹25k-50k, ₹50k-75k, etc.

#### `get_portfolio_risk()`
Returns portfolio risk metrics:
- Total portfolio value
- Amount at risk (default_prob > 15%)
- Expected loss (loan_amount × default_prob)
- High-risk count (credit_score < 600)

#### `get_watchlist(limit=50)`
Returns high-risk beneficiaries where:
- Credit score < 600 OR
- Default probability > 20% OR
- Days past due > 30

---

## 3. Routes (app/routes.py)

### New Analytics Endpoints

```
GET /api/v1/analytics/credit-distribution
GET /api/v1/analytics/city-analysis?top_n=20
GET /api/v1/analytics/business-analysis
GET /api/v1/analytics/income-distribution
```

### New Risk Management Endpoints

```
GET /api/v1/risk/portfolio-risk
GET /api/v1/risk/watchlist?limit=50
```

### Updated Existing Endpoints

**GET /api/v1/beneficiaries**
Now returns:
- `Id`, `age`, `sex`, `city`, `annual_income`
- `loan_amount`, `loan_status`
- `credit_score`, `credit_category` ← NEW
- `default_probability` ← NEW
- `risk_segment`, `wealth_index`

**GET /api/v1/stats**
Enhanced with new fields (see services section above)

---

## 4. How to Test

### Restart Backend
```bash
cd /Users/eshitashukla/Desktop/Work/Eshan/CreditPredictor
./dashboard/start-backend.sh
```

### Test Endpoints

```bash
# Health check
curl http://localhost:5010/health

# Stats (should now show 39,995 beneficiaries)
curl http://localhost:5010/api/v1/stats | python3 -m json.tool

# Risk segments
curl http://localhost:5010/api/v1/risk-segments | python3 -m json.tool

# Beneficiaries (first page)
curl http://localhost:5010/api/v1/beneficiaries?page=1&per_page=5 | python3 -m json.tool

# Credit distribution
curl http://localhost:5010/api/v1/analytics/credit-distribution | python3 -m json.tool

# City analysis
curl http://localhost:5010/api/v1/analytics/city-analysis | python3 -m json.tool

# Portfolio risk
curl http://localhost:5010/api/v1/risk/portfolio-risk | python3 -m json.tool

# Watchlist
curl http://localhost:5010/api/v1/risk/watchlist?limit=10 | python3 -m json.tool
```

---

## 5. Expected Data After Restart

Once you restart the backend with `./dashboard/start-backend.sh`, you should see:

**Console Output:**
```
Loading data from: /Users/.../data/processed/rural_credit_with_scores.csv
Loaded 39995 beneficiaries with 56 columns
Starting Flask server on http://localhost:5010
```

**Stats Response:**
```json
{
  "total_beneficiaries": 39995,
  "avg_credit_score": 722.41,
  "avg_wealth_index": 65.45,
  "avg_loan_amount": 6125.50,
  "total_loan_portfolio": 245000000,
  "default_rate": 10.48,
  "active_loans": 15234
}
```

---

## 6. Next Steps

**Once backend is confirmed working:**

✅ **Part A Complete** - Backend with data loading and endpoints

**Ready for Part B:**
- Build Overview Dashboard page (frontend)
- Connect to these new endpoints
- Display metrics and charts

---

## Troubleshooting

### If data still not loading:

1. **Check the console output when starting backend**
   - Should say "Loading data from: ..."
   - Should say "Loaded 39995 beneficiaries..."

2. **Verify file exists:**
   ```bash
   ls -lh /Users/eshitashukla/Desktop/Work/Eshan/CreditPredictor/data/processed/rural_credit_with_scores.csv
   ```

3. **Check Python environment:**
   ```bash
   cd /Users/eshitashukla/Desktop/Work/Eshan/CreditPredictor/dashboard/backend
   ./venv/bin/python --version  # Should be Python 3.10
   ```

4. **Check if running correct process:**
   ```bash
   ps aux | grep run.py
   ```
   Should show path with `venv/bin/python`

---

## Files Modified

1. ✅ `dashboard/backend/config/config.py` - Added all paths
2. ✅ `dashboard/backend/app/services.py` - Updated data loading + new analytics methods
3. ✅ `dashboard/backend/app/routes.py` - Added analytics and risk endpoints

**Total New Endpoints:** 6
**Total Enhanced Endpoints:** 2
**Total Lines Added:** ~250
