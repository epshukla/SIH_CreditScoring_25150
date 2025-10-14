/**
 * Sidebar Component
 * Collapsible sidebar navigation with routing
 */

import React, { useState } from 'react';
import {
  Drawer,
  List,
  ListItem,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  IconButton,
  Box,
  Typography,
  Divider,
  Switch,
  Tooltip,
  Toolbar,
} from '@mui/material';
import {
  Dashboard,
  People,
  Assessment,
  Psychology,
  ChevronLeft,
  ChevronRight,
  Code as CodeIcon,
  Brightness4,
  Brightness7,
} from '@mui/icons-material';
import { Link, useLocation } from 'react-router-dom';
import { useDeveloperInsights } from '../../contexts/DeveloperInsightsContext';

const drawerWidthOpen = 240;
const drawerWidthClosed = 72;

const Sidebar = ({ currentTheme, toggleTheme }) => {
  const location = useLocation();
  const { enabled: devInsightsEnabled, toggle: toggleDevInsights } = useDeveloperInsights();
  const [open, setOpen] = useState(true);

  const navItems = [
    { label: 'Dashboard', path: '/', icon: <Dashboard /> },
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

  const toggleDrawer = () => {
    setOpen(!open);
  };

  return (
    <Drawer
      variant="permanent"
      sx={{
        width: open ? drawerWidthOpen : drawerWidthClosed,
        flexShrink: 0,
        '& .MuiDrawer-paper': {
          width: open ? drawerWidthOpen : drawerWidthClosed,
          boxSizing: 'border-box',
          transition: 'width 0.3s',
          overflowX: 'hidden',
          backgroundColor: 'primary.main',
          color: 'primary.contrastText',
        },
      }}
    >
      {/* Header */}
      <Box
        sx={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: open ? 'space-between' : 'center',
          p: 2,
          minHeight: 64,
        }}
      >
        {open && (
          <Typography variant="h6" noWrap sx={{ fontWeight: 'bold', color: 'inherit' }}>
            NBCFDC Credit
          </Typography>
        )}
        <IconButton onClick={toggleDrawer} sx={{ color: 'inherit' }}>
          {open ? <ChevronLeft /> : <ChevronRight />}
        </IconButton>
      </Box>

      <Divider sx={{ backgroundColor: 'rgba(255,255,255,0.12)' }} />

      {/* Navigation Items */}
      <List sx={{ flexGrow: 1, pt: 2 }}>
        {navItems.map((item) => (
          <ListItem key={item.path} disablePadding sx={{ display: 'block' }}>
            <ListItemButton
              component={Link}
              to={item.path}
              selected={isActive(item.path)}
              sx={{
                minHeight: 48,
                justifyContent: open ? 'initial' : 'center',
                px: 2.5,
                '&.Mui-selected': {
                  backgroundColor: 'rgba(255,255,255,0.16)',
                  '&:hover': {
                    backgroundColor: 'rgba(255,255,255,0.24)',
                  },
                },
                '&:hover': {
                  backgroundColor: 'rgba(255,255,255,0.08)',
                },
              }}
            >
              <ListItemIcon
                sx={{
                  minWidth: 0,
                  mr: open ? 3 : 'auto',
                  justifyContent: 'center',
                  color: 'inherit',
                }}
              >
                {item.icon}
              </ListItemIcon>
              <ListItemText
                primary={item.label}
                sx={{
                  opacity: open ? 1 : 0,
                  color: 'inherit',
                }}
              />
            </ListItemButton>
          </ListItem>
        ))}
      </List>

      <Divider sx={{ backgroundColor: 'rgba(255,255,255,0.12)' }} />

      {/* Bottom Controls */}
      <Box sx={{ p: 2 }}>
        {/* Developer Mode Toggle */}
        <Tooltip title="Developer Insights Mode" placement="right">
          <Box
            sx={{
              display: 'flex',
              alignItems: 'center',
              justifyContent: open ? 'space-between' : 'center',
              mb: 1,
              p: 1,
              borderRadius: 1,
              backgroundColor: devInsightsEnabled ? 'rgba(255,255,255,0.16)' : 'transparent',
            }}
          >
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              <CodeIcon sx={{ fontSize: 20, color: 'inherit' }} />
              {open && (
                <Typography variant="body2" sx={{ color: 'inherit' }}>
                  Dev Mode
                </Typography>
              )}
            </Box>
            {open && (
              <Switch
                checked={devInsightsEnabled}
                onChange={toggleDevInsights}
                size="small"
                sx={{
                  '& .MuiSwitch-thumb': {
                    color: 'white',
                  },
                  '& .MuiSwitch-track': {
                    backgroundColor: devInsightsEnabled ? 'rgba(255,255,255,0.5)' : 'rgba(255,255,255,0.3)',
                  },
                }}
              />
            )}
          </Box>
        </Tooltip>

        {/* Theme Toggle */}
        <Tooltip title={`Switch to ${currentTheme === 'light' ? 'dark' : 'light'} mode`} placement="right">
          <IconButton
            onClick={toggleTheme}
            sx={{
              color: 'inherit',
              width: '100%',
              justifyContent: open ? 'flex-start' : 'center',
              px: 1,
            }}
          >
            {currentTheme === 'dark' ? <Brightness7 /> : <Brightness4 />}
            {open && (
              <Typography variant="body2" sx={{ ml: 1, color: 'inherit' }}>
                {currentTheme === 'light' ? 'Dark' : 'Light'} Mode
              </Typography>
            )}
          </IconButton>
        </Tooltip>
      </Box>
    </Drawer>
  );
};

export default Sidebar;
