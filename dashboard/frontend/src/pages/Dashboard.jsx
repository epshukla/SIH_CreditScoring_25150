import React from 'react';
import {
  Box,
  AppBar,
  Toolbar,
  Typography,
  IconButton,
  Container,
  Paper,
} from '@mui/material';
import {
  Brightness4 as DarkModeIcon,
  Brightness7 as LightModeIcon,
} from '@mui/icons-material';

function Dashboard({ toggleTheme, currentTheme }) {
  return (
    <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: '100vh' }}>
      {/* App Bar */}
      <AppBar position="static">
        <Toolbar>
          <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
            Credit Scoring Dashboard
          </Typography>
          <IconButton color="inherit" onClick={toggleTheme}>
            {currentTheme === 'dark' ? <LightModeIcon /> : <DarkModeIcon />}
          </IconButton>
        </Toolbar>
      </AppBar>

      {/* Main Content */}
      <Container maxWidth="lg" sx={{ mt: 4, mb: 4, flexGrow: 1 }}>
        <Paper
          sx={{
            p: 4,
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            minHeight: 400,
          }}
        >
          <Typography variant="h3" gutterBottom>
            Welcome to the Credit Scoring Dashboard
          </Typography>
          <Typography variant="body1" color="text.secondary" align="center" sx={{ mt: 2 }}>
            This dashboard is currently being built. The backend and frontend infrastructure is now in place.
            <br />
            Coming soon: Credit scoring analytics, beneficiary management, and risk assessment tools.
          </Typography>
        </Paper>
      </Container>
    </Box>
  );
}

export default Dashboard;
