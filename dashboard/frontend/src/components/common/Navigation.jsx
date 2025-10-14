/**
 * Navigation Component
 * Top navigation bar with routing
 */

import React from 'react';
import {
  AppBar,
  Toolbar,
  Typography,
  Button,
  Box,
  IconButton,
  Menu,
  MenuItem,
  Switch,
  Tooltip,
} from '@mui/material';
import {
  Dashboard,
  People,
  Assessment,
  Psychology,
  Brightness4,
  Brightness7,
  Code as CodeIcon,
} from '@mui/icons-material';
import { Link, useLocation } from 'react-router-dom';
import { useDeveloperInsights } from '../../contexts/DeveloperInsightsContext';

const Navigation = ({ currentTheme, toggleTheme }) => {
  const location = useLocation();
  const { enabled: devInsightsEnabled, toggle: toggleDevInsights } = useDeveloperInsights();

  const navItems = [
    { label: 'Overview', path: '/', icon: <Dashboard /> },
    { label: 'Beneficiaries', path: '/beneficiaries', icon: <People /> },
    { label: 'Analytics', path: '/analytics', icon: <Assessment /> },
    { label: 'Model Insights', path: '/model-insights', icon: <Psychology /> },
  ];

  const isActive = (path) => {
    if (path === '/') {
      return location.pathname === '/';
    }
    return location.pathname.startsWith(path);
  };

  return (
    <AppBar position="sticky" elevation={2}>
      <Toolbar>
        <Typography variant="h6" component="div" sx={{ mr: 4, fontWeight: 'bold' }}>
          NBCFDC Credit Scoring
        </Typography>

        <Box sx={{ flexGrow: 1, display: 'flex', gap: 1 }}>
          {navItems.map((item) => (
            <Button
              key={item.path}
              component={Link}
              to={item.path}
              startIcon={item.icon}
              sx={{
                color: isActive(item.path) ? 'primary.contrastText' : 'rgba(255,255,255,0.7)',
                backgroundColor: isActive(item.path)
                  ? 'rgba(255,255,255,0.1)'
                  : 'transparent',
                '&:hover': {
                  backgroundColor: 'rgba(255,255,255,0.2)',
                },
              }}
            >
              {item.label}
            </Button>
          ))}
        </Box>

        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <Tooltip title="Developer Insights Mode">
            <Box sx={{ display: 'flex', alignItems: 'center', mr: 1 }}>
              <CodeIcon sx={{ fontSize: 20, mr: 0.5, color: devInsightsEnabled ? 'primary.light' : 'inherit' }} />
              <Switch
                checked={devInsightsEnabled}
                onChange={toggleDevInsights}
                size="small"
                sx={{
                  '& .MuiSwitch-thumb': {
                    color: devInsightsEnabled ? 'primary.light' : 'grey.400',
                  },
                  '& .MuiSwitch-track': {
                    backgroundColor: devInsightsEnabled ? 'primary.light' : 'grey.600',
                  },
                }}
              />
            </Box>
          </Tooltip>

          <IconButton onClick={toggleTheme} color="inherit">
            {currentTheme === 'dark' ? <Brightness7 /> : <Brightness4 />}
          </IconButton>
        </Box>
      </Toolbar>
    </AppBar>
  );
};

export default Navigation;
