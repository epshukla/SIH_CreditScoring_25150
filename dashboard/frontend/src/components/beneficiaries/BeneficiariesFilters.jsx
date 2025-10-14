/**
 * Beneficiaries Filters Component
 * Search and filter controls for beneficiaries list
 */

import React from 'react';
import {
  Paper,
  TextField,
  Grid,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  Box,
  Typography,
} from '@mui/material';
import { Search as SearchIcon, FilterList as FilterIcon, Clear as ClearIcon } from '@mui/icons-material';

const BeneficiariesFilters = ({ filters, onFilterChange, onSearch, onClear }) => {
  const handleChange = (field, value) => {
    onFilterChange({ ...filters, [field]: value });
  };

  return (
    <Paper sx={{ p: 3, mb: 3 }}>
      <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
        <FilterIcon sx={{ mr: 1, color: 'primary.main' }} />
        <Typography variant="h6">Filters</Typography>
      </Box>

      <Grid container spacing={2}>
        {/* Search by ID or City */}
        <Grid item xs={12} md={4}>
          <TextField
            fullWidth
            label="Search"
            placeholder="Search by ID or city..."
            value={filters.search || ''}
            onChange={(e) => handleChange('search', e.target.value)}
            InputProps={{
              startAdornment: <SearchIcon sx={{ color: 'action.active', mr: 1 }} />,
            }}
          />
        </Grid>

        {/* Credit Score Range */}
        <Grid item xs={12} md={4}>
          <FormControl fullWidth>
            <InputLabel>Credit Score Range</InputLabel>
            <Select
              value={filters.creditScoreRange || 'all'}
              onChange={(e) => handleChange('creditScoreRange', e.target.value)}
              label="Credit Score Range"
            >
              <MenuItem value="all">All Scores</MenuItem>
              <MenuItem value="poor">Poor (300-579)</MenuItem>
              <MenuItem value="fair">Fair (580-669)</MenuItem>
              <MenuItem value="good">Good (670-739)</MenuItem>
              <MenuItem value="very-good">Very Good (740-799)</MenuItem>
              <MenuItem value="exceptional">Exceptional (800-850)</MenuItem>
            </Select>
          </FormControl>
        </Grid>

        {/* Risk Segment */}
        <Grid item xs={12} md={4}>
          <FormControl fullWidth>
            <InputLabel>Risk Segment</InputLabel>
            <Select
              value={filters.riskSegment || 'all'}
              onChange={(e) => handleChange('riskSegment', e.target.value)}
              label="Risk Segment"
            >
              <MenuItem value="all">All Segments</MenuItem>
              <MenuItem value="Low Risk - High Need">Low Risk - High Need</MenuItem>
              <MenuItem value="Low Risk - Low Need">Low Risk - Low Need</MenuItem>
              <MenuItem value="High Risk - High Need">High Risk - High Need</MenuItem>
              <MenuItem value="High Risk - Low Need">High Risk - Low Need</MenuItem>
            </Select>
          </FormControl>
        </Grid>

        {/* Gender */}
        <Grid item xs={12} md={3}>
          <FormControl fullWidth>
            <InputLabel>Gender</InputLabel>
            <Select
              value={filters.gender || 'all'}
              onChange={(e) => handleChange('gender', e.target.value)}
              label="Gender"
            >
              <MenuItem value="all">All</MenuItem>
              <MenuItem value="M">Male</MenuItem>
              <MenuItem value="F">Female</MenuItem>
            </Select>
          </FormControl>
        </Grid>

        {/* Loan Status */}
        <Grid item xs={12} md={3}>
          <FormControl fullWidth>
            <InputLabel>Loan Status</InputLabel>
            <Select
              value={filters.loanStatus || 'all'}
              onChange={(e) => handleChange('loanStatus', e.target.value)}
              label="Loan Status"
            >
              <MenuItem value="all">All Status</MenuItem>
              <MenuItem value="Current">Current</MenuItem>
              <MenuItem value="Fully Paid">Fully Paid</MenuItem>
              <MenuItem value="Default">Default</MenuItem>
            </Select>
          </FormControl>
        </Grid>

        {/* Credit Category */}
        <Grid item xs={12} md={3}>
          <FormControl fullWidth>
            <InputLabel>Credit Category</InputLabel>
            <Select
              value={filters.creditCategory || 'all'}
              onChange={(e) => handleChange('creditCategory', e.target.value)}
              label="Credit Category"
            >
              <MenuItem value="all">All Categories</MenuItem>
              <MenuItem value="Poor">Poor</MenuItem>
              <MenuItem value="Fair">Fair</MenuItem>
              <MenuItem value="Good">Good</MenuItem>
              <MenuItem value="Very Good">Very Good</MenuItem>
              <MenuItem value="Exceptional">Exceptional</MenuItem>
            </Select>
          </FormControl>
        </Grid>

        {/* Action Buttons */}
        <Grid item xs={12} md={3}>
          <Box sx={{ display: 'flex', gap: 1, height: '100%', alignItems: 'flex-end' }}>
            <Button
              variant="contained"
              fullWidth
              onClick={onSearch}
              startIcon={<SearchIcon />}
            >
              Search
            </Button>
            <Button
              variant="outlined"
              onClick={onClear}
              startIcon={<ClearIcon />}
            >
              Clear
            </Button>
          </Box>
        </Grid>
      </Grid>
    </Paper>
  );
};

export default BeneficiariesFilters;
