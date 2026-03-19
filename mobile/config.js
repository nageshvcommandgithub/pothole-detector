// API Configuration
export const API_CONFIG = {
  // Update this with your backend URL
  BASE_URL: 'http://localhost:8000',
  API_VERSION: '/api/v1',

  // For testing on physical device, use your computer's IP
  // BASE_URL: 'http://192.168.1.100:8000',
};

export const API_ENDPOINTS = {
  POTHOLES: `${API_CONFIG.BASE_URL}${API_CONFIG.API_VERSION}/potholes`,
  STATS: `${API_CONFIG.BASE_URL}${API_CONFIG.API_VERSION}/potholes/stats`,
  NEARBY: `${API_CONFIG.BASE_URL}${API_CONFIG.API_VERSION}/potholes/nearby`,
};
