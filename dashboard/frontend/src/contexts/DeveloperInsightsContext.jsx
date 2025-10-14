/**
 * Developer Insights Context
 * Provides a toggle for showing developer insights across the app
 */

import React, { createContext, useContext, useState } from 'react';

const DeveloperInsightsContext = createContext();

export const useDeveloperInsights = () => {
  const context = useContext(DeveloperInsightsContext);
  if (!context) {
    throw new Error('useDeveloperInsights must be used within DeveloperInsightsProvider');
  }
  return context;
};

export const DeveloperInsightsProvider = ({ children }) => {
  const [enabled, setEnabled] = useState(false);

  const toggle = () => setEnabled((prev) => !prev);

  return (
    <DeveloperInsightsContext.Provider value={{ enabled, toggle, setEnabled }}>
      {children}
    </DeveloperInsightsContext.Provider>
  );
};
