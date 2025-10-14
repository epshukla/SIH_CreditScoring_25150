/**
 * ErrorMessage Component
 * Displays error messages
 */

import React from 'react';
import { Alert, Box } from '@mui/material';

const ErrorMessage = ({ message, severity = 'error' }) => {
  return (
    <Box sx={{ my: 2 }}>
      <Alert severity={severity}>{message}</Alert>
    </Box>
  );
};

export default ErrorMessage;
