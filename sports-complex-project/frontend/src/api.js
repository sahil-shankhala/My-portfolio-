import axios from 'axios';

// Dynamically use current host so it works seamlessly on both PC (localhost) and Mobile Phone (LAN IP)
const API_HOST = typeof window !== 'undefined' ? window.location.hostname : '127.0.0.1';
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || `http://${API_HOST}:8000/api`;

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('sports_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

let isRefreshing = false;
let failedQueue = [];

const processQueue = (error, token = null) => {
  failedQueue.forEach(prom => {
    if (error) {
      prom.reject(error);
    } else {
      prom.resolve(token);
    }
  });
  failedQueue = [];
};

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    // Handle 401 Unauthorized (Expired or invalid token)
    if (error.response?.status === 401 && !originalRequest._retry) {
      if (originalRequest.url?.includes('/auth/login/') || originalRequest.url?.includes('/auth/refresh/')) {
        return Promise.reject(error);
      }

      const refreshToken = localStorage.getItem('sports_refresh');
      if (!refreshToken) {
        localStorage.removeItem('sports_token');
        localStorage.removeItem('sports_refresh');
        localStorage.removeItem('sports_user');
        window.dispatchEvent(new CustomEvent('sports_auth_logout'));
        return Promise.reject(error);
      }

      if (isRefreshing) {
        return new Promise((resolve, reject) => {
          failedQueue.push({ resolve, reject });
        })
          .then((token) => {
            originalRequest.headers.Authorization = `Bearer ${token}`;
            return api(originalRequest);
          })
          .catch((err) => Promise.reject(err));
      }

      originalRequest._retry = true;
      isRefreshing = true;

      try {
        const res = await axios.post(`${API_BASE_URL}/auth/refresh/`, { refresh: refreshToken });
        const newToken = res.data.access;
        localStorage.setItem('sports_token', newToken);
        api.defaults.headers.common.Authorization = `Bearer ${newToken}`;
        originalRequest.headers.Authorization = `Bearer ${newToken}`;
        processQueue(null, newToken);
        return api(originalRequest);
      } catch (refreshErr) {
        processQueue(refreshErr, null);
        localStorage.removeItem('sports_token');
        localStorage.removeItem('sports_refresh');
        localStorage.removeItem('sports_user');
        window.dispatchEvent(new CustomEvent('sports_auth_logout'));
        return Promise.reject(refreshErr);
      } finally {
        isRefreshing = false;
      }
    }

    return Promise.reject(error);
  }
);

export const authAPI = {
  login: (username, password) => api.post('/auth/login/', { username, password }),
  refreshToken: (refresh) => api.post('/auth/refresh/', { refresh }),
  register: (data) => api.post('/auth/register/', data),
  addCandidate: (data) => api.post('/auth/add-candidate/', data),
  getCurrentUser: () => api.get('/auth/me/'),
};

export const sportsAPI = {
  getStats: () => api.get('/dashboard-stats/'),
  getSports: () => api.get('/sports/'),
  getTeams: () => api.get('/teams/'),
  createTeam: (data) => api.post('/teams/', data),
  updateTeam: (id, data) => api.patch(`/teams/${id}/`, data),
  deleteTeam: (id) => api.delete(`/teams/${id}/`),
  getPlayers: (params) => api.get('/players/', { params }),
  updatePlayer: (id, data) => api.patch(`/players/${id}/`, data),
  updatePlayerStats: (id, data) => api.post(`/players/${id}/update_stats/`, data),
  getTournaments: () => api.get('/tournaments/'),
  createTournament: (data) => api.post('/tournaments/', data),
  getMatches: () => api.get('/matches/'),
  createMatch: (data) => api.post('/matches/', data),
  updateMatchScore: (id, data) => api.post(`/matches/${id}/update_score/`, data),
  getAttendance: (params) => api.get('/attendance/', { params }),
  markAttendance: (data) => api.post('/attendance/', data),
  bulkSaveAttendance: (data) => api.post('/attendance/bulk_save/', data),
  getBookings: () => api.get('/bookings/'),
  createBooking: (data) => api.post('/bookings/', data),
  updateBookingStatus: (id, status, remarks) => api.post(`/bookings/${id}/change_status/`, { status, remarks }),
  getEquipment: () => api.get('/equipment/'),
  createEquipment: (data) => api.post('/equipment/', data),
  updateEquipment: (id, data) => api.patch(`/equipment/${id}/`, data),
  deleteEquipment: (id) => api.delete(`/equipment/${id}/`),
  getEquipmentIssues: () => api.get('/equipment-issues/'),
  requestEquipment: (data) => api.post('/equipment-issues/', data),
  updateEquipmentIssueStatus: (id, status, remarks = '') => api.post(`/equipment-issues/${id}/change_status/`, { status, remarks }),
  toggleEquipmentStock: (id, in_stock) => api.post(`/equipment/${id}/toggle_stock/`, { in_stock }),
  getCertificates: () => api.get('/certificates/'),
  createCertificate: (data) => api.post('/certificates/', data),
  verifyCertificate: (code) => api.get('/certificates/verify/', { params: { code } }),
  getNotifications: (params) => api.get('/notifications/', { params }),
  markNotificationRead: (id) => api.patch(`/notifications/${id}/`, { is_read: true }),
  getFeedback: (params) => api.get('/feedback/', { params }),
  submitFeedback: (data) => api.post('/feedback/', data),
  replyFeedback: (id, admin_reply, status) => api.post(`/feedback/${id}/reply/`, { admin_reply, status }),
  getOrganizations: () => api.get('/organizations/'),
  createOrganization: (data) => api.post('/organizations/', data),
  deleteOrganization: (id) => api.delete(`/organizations/${id}/`),
  assignOrganizationCoach: (id, coach_id) => api.post(`/organizations/${id}/assign_coach/`, { coach_id }),
  getCoachHistory: () => api.get('/coach-history/'),
  getTestReports: (params) => api.get('/test-reports/', { params }),
  createTestReport: (data) => api.post('/test-reports/', data),
  search: (q) => api.get('/search/', { params: { q } }),
};

export default api;

