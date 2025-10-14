import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider, createTheme, CssBaseline } from '@mui/material';
import { getTheme } from './utils/theme';
import Dashboard from './pages/Dashboard';

function App() {
  // State to manage current theme
  const [currentTheme, setCurrentTheme] = useState('light');

  // Create MUI theme from our custom theme config
  const theme = createTheme(getTheme(currentTheme));

  // Function to toggle theme (can be called from anywhere in the app)
  const toggleTheme = () => {
    setCurrentTheme((prev) => (prev === 'light' ? 'dark' : 'light'));
  };

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Router>
        <Routes>
          <Route
            path="/"
            element={<Dashboard toggleTheme={toggleTheme} currentTheme={currentTheme} />}
          />
        </Routes>
      </Router>
    </ThemeProvider>
  );
}

export default App;
