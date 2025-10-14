# Credit Scoring Dashboard

Full-stack dashboard for NBCFDC Credit Scoring System with React frontend and Flask backend.

---

## Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### 1. Backend Setup

```bash
cd backend

# Create virtual environment (if not exists)
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run Flask server
python run.py
```

Backend runs on: **http://localhost:5000**

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend runs on: **http://localhost:3000**

---

## Project Structure

```
dashboard/
├── backend/
│   ├── app/
│   │   ├── __init__.py       # Flask app factory
│   │   ├── routes.py         # API endpoints
│   │   └── services.py       # Business logic
│   ├── config/
│   │   └── config.py         # Configuration
│   ├── requirements.txt      # Python dependencies
│   └── run.py                # Entry point
│
└── frontend/
    ├── src/
    │   ├── components/       # Reusable components
    │   ├── pages/
    │   │   └── Dashboard.jsx # Main dashboard page
    │   ├── utils/
    │   │   └── theme.js      # Theme configuration
    │   ├── App.jsx           # Main app component
    │   └── main.jsx          # Entry point
    ├── index.html
    ├── package.json
    └── vite.config.js        # Build configuration
```

---

## API Endpoints

Base URL: `http://localhost:5000/api/v1`

### Available Endpoints

| Endpoint | Method | Description | Example |
|----------|--------|-------------|---------|
| `/health` | GET | Health check | `curl http://localhost:5000/health` |
| `/stats` | GET | Overall statistics | `curl http://localhost:5000/api/v1/stats` |
| `/risk-segments` | GET | Risk distribution | `curl http://localhost:5000/api/v1/risk-segments` |
| `/beneficiaries` | GET | List beneficiaries | `curl http://localhost:5000/api/v1/beneficiaries?page=1&per_page=20` |
| `/beneficiaries/<id>` | GET | Get beneficiary | `curl http://localhost:5000/api/v1/beneficiaries/1` |
| `/score` | POST | Calculate score | `curl -X POST http://localhost:5000/api/v1/score -H "Content-Type: application/json" -d '{...}'` |

---

## Theme Customization

### Change Theme

Edit `frontend/src/App.jsx`:

```javascript
const [currentTheme, setCurrentTheme] = useState('light'); // Options: 'light', 'dark', 'nbcfdc'
```

### Available Themes

1. **Light Theme**: Clean, bright interface (default)
2. **Dark Theme**: Dark mode for reduced eye strain
3. **NBCFDC Theme**: Government/professional styling

### Create Custom Theme

Edit `frontend/src/utils/theme.js`:

```javascript
export const myCustomTheme = {
  palette: {
    mode: 'light',
    primary: {
      main: '#1976d2',  // Your primary color
      light: '#42a5f5',
      dark: '#1565c0',
    },
    secondary: {
      main: '#dc004e',  // Your secondary color
    },
    background: {
      default: '#f5f5f5',
      paper: '#ffffff',
    },
  },
  typography: {
    fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
  },
};
```

Then add to the `getTheme` function:

```javascript
export const getTheme = (themeName = 'light') => {
  const themes = {
    light: lightTheme,
    dark: darkTheme,
    nbcfdc: nbcfdcTheme,
    custom: myCustomTheme,  // Add your theme
  };
  return themes[themeName] || lightTheme;
};
```

---

## Development

### Backend Development

```bash
cd backend

# Run in debug mode
FLASK_ENV=development python run.py

# Run tests (when available)
pytest tests/
```

### Frontend Development

```bash
cd frontend

# Development server with hot reload
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

---

## Configuration

### Backend Configuration

Edit `backend/config/config.py`:

```python
class DevelopmentConfig(Config):
    DEBUG = True
    # Add your settings
    DATABASE_URI = 'sqlite:///dev.db'
```

### Frontend Configuration

Edit `frontend/vite.config.js`:

```javascript
export default defineConfig({
  server: {
    port: 3000,  // Change port
    proxy: {
      '/api': {
        target: 'http://localhost:5000',  // Backend URL
      },
    },
  },
});
```

---

## Environment Variables

### Backend (.env)

Create `backend/.env`:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///credit_scoring.db
```

### Frontend (.env)

Create `frontend/.env`:

```env
VITE_API_URL=http://localhost:5000
```

---

## Deployment

### Production Build

```bash
# Backend
cd backend
gunicorn -w 4 -b 0.0.0.0:5000 run:app

# Frontend
cd frontend
npm run build
# Serve the dist/ folder with nginx or similar
```

### Docker (Coming Soon)

```bash
docker-compose up --build
```

---

## Troubleshooting

### Backend Issues

**Port 5000 already in use**:
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9
```

**Module not found**:
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### Frontend Issues

**Port 3000 already in use**:
- Change port in `vite.config.js`
- Or kill process: `lsof -ti:3000 | xargs kill -9`

**npm install fails**:
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

**API calls failing (CORS)**:
- Ensure Flask-CORS is installed
- Check proxy configuration in `vite.config.js`

---

## Features Roadmap

### Current (v1.0)
- ✅ Flask REST API
- ✅ React frontend with MUI
- ✅ Theme switching (Light/Dark/NBCFDC)
- ✅ Basic dashboard layout

### Next Sprint
- 🔄 Data visualization (charts, graphs)
- 🔄 Beneficiary listing with filters
- 🔄 Risk segment analytics
- 🔄 Credit score calculator

### Future
- 📋 Real-time credit scoring
- 📋 PDF report generation
- 📋 User authentication
- 📋 Admin panel
- 📋 Notification system

---

## Tech Stack

### Backend
- Flask 3.0.0
- Flask-CORS 4.0.0
- pandas, numpy
- scikit-learn
- joblib

### Frontend
- React 18.2.0
- Material-UI 5.15.0
- Recharts 2.10.3
- React Router 6.20.0
- Axios 1.6.2
- Vite 5.0.8

---

## Contributing

1. Create feature branch
2. Make changes
3. Test locally
4. Submit pull request

---

## License

© 2025 NBCFDC - Ministry of Social Justice & Empowerment

---

**Last Updated**: October 13, 2025
