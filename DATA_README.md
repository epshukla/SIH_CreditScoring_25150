# Data Files - Not Included in Git

The data files are too large for GitHub (> 100MB) and are excluded via `.gitignore`.

## Required Data Files

### To run this project, you need the following data files:

**Location: `data/processed/`**
- ✅ `rural_credit_with_scores.csv` (18.55 MB) - **PRIMARY FILE**
  - Contains 39,995 beneficiaries
  - Includes credit scores, risk segments, default probabilities
  - Required for backend to function

**Location: `data/raw/`**
- Original datasets downloaded from Kaggle
- Can be regenerated using data processing scripts

**Location: `models/`**
- ✅ `credit_scoring_model.pkl` - Trained XGBoost model
- ✅ `credit_scoring_scaler.pkl` - Feature scaler
- ✅ `feature_names.pkl` - Feature list
- ✅ `label_encoders.pkl` - Categorical encoders
- ✅ `shap_explainer.pkl` - SHAP explainer
- ✅ `model_performance.json` - Model metrics

## How to Get the Data

### Option 1: Generate from Scratch
Run the data pipeline scripts in order:

```bash
# 1. Download raw data (requires Kaggle API token)
python src/data_acquisition.py

# 2. Clean data
python src/data_cleaning.py

# 3. Engineer features
python src/feature_engineering.py

# 4. Generate repayment data
python src/generate_repayment_data.py

# 5. Convert to credit scores
python src/credit_score_converter.py

# 6. Train model
python src/train_credit_model.py
```

### Option 2: Get from Team Member
If you're collaborating, ask for:
- `data/processed/rural_credit_with_scores.csv`
- `models/*.pkl` files

Place them in the respective directories.

## Folder Structure

```
CreditPredictor/
├── data/
│   ├── raw/              # Original datasets (excluded from git)
│   └── processed/        # Cleaned datasets (excluded from git)
│       └── rural_credit_with_scores.csv  ← REQUIRED
├── models/               # Trained models (excluded from git)
│   ├── credit_scoring_model.pkl          ← REQUIRED
│   ├── credit_scoring_scaler.pkl         ← REQUIRED
│   └── ...
└── src/                  # Processing scripts (included in git)
```

## File Sizes (for reference)

| File | Size | Description |
|------|------|-------------|
| rural_credit_with_scores.csv | 18.55 MB | Main dataset with scores |
| credit_scoring_model.pkl | ~2 MB | XGBoost model |
| shap_explainer.pkl | ~95 KB | SHAP explainer |

## Backend Configuration

The backend automatically looks for data at:
```
/Users/.../CreditPredictor/data/processed/rural_credit_with_scores.csv
```

If the file is missing, you'll see:
```
No data file found. Creating empty dataframe.
```

And the API will return:
```json
{
  "total_beneficiaries": 0,
  "avg_credit_score": 0,
  ...
}
```

## Why Not in Git?

- GitHub has a 100MB file size limit
- Large data files make repository slow to clone
- Data can be regenerated from source
- Better to use Git LFS or external storage for large files

## Git LFS (Optional)

If you want to track large files with Git:

```bash
# Install Git LFS
brew install git-lfs  # macOS
# or
apt-get install git-lfs  # Linux

# Initialize
git lfs install

# Track large files
git lfs track "data/processed/*.csv"
git lfs track "models/*.pkl"

# Commit .gitattributes
git add .gitattributes
git commit -m "Configure Git LFS"
```

---

**For questions, see the main README.md**
