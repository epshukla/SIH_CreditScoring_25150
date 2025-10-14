/**
 * Main App Component
 * Sets up routing, theme, and layout
 */

import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider, createTheme, CssBaseline, Box } from '@mui/material';
import { getTheme } from './utils/theme';
import { Sidebar } from './components/common';
import { DeveloperInsightsProvider } from './contexts/DeveloperInsightsContext';

// Import pages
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
      <DeveloperInsightsProvider>
        <Router>
          <Box sx={{ display: 'flex', minHeight: '100vh' }}>
            {/* Sidebar Navigation */}
            <Sidebar currentTheme={currentTheme} toggleTheme={toggleTheme} />

            {/* Main Content */}
            <Box
              component="main"
              sx={{
                flexGrow: 1,
                p: 3,
                backgroundColor: 'background.default',
                minHeight: '100vh',
              }}
            >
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
      </DeveloperInsightsProvider>
    </ThemeProvider>
  );
}

export default App;
