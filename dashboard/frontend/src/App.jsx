/**
 * Main App Component
 * Sets up routing, theme, and layout
 */

import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider, createTheme, CssBaseline, Box } from '@mui/material';
import { getTheme } from './utils/theme';
import Navigation from './components/common/Navigation';

// Import pages (we'll create these next)
import OverviewPage from './pages/Overview/OverviewPage';
import BeneficiariesPage from './pages/Beneficiaries/BeneficiariesPage';
import BeneficiaryDetailPage from './pages/BeneficiaryDetail/BeneficiaryDetailPage';
import AnalyticsPage from './pages/Analytics/AnalyticsPage';
import ModelInsightsPage from './pages/ModelInsights/ModelInsightsPage';

function App() {
  const [currentTheme, setCurrentTheme] = useState('light');

  const toggleTheme = () => {
    setCurrentTheme((prev) => (prev === 'light' ? 'dark' : 'light'));
  };

  const theme = createTheme(getTheme(currentTheme));

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Router>
        <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: '100vh' }}>
          <Navigation currentTheme={currentTheme} toggleTheme={toggleTheme} />

          <Box component="main" sx={{ flexGrow: 1, p: 3, backgroundColor: 'background.default' }}>
            <Routes>
              <Route path="/" element={<OverviewPage />} />
              <Route path="/beneficiaries" element={<BeneficiariesPage />} />
              <Route path="/beneficiaries/:id" element={<BeneficiaryDetailPage />} />
              <Route path="/analytics" element={<AnalyticsPage />} />
              <Route path="/model-insights" element={<ModelInsightsPage />} />
            </Routes>
          </Box>
        </Box>
      </Router>
    </ThemeProvider>
  );
}

export default App;
