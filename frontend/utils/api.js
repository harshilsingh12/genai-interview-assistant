import axios from 'axios';
import Cookies from 'js-cookie';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use((config) => {
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => Promise.reject(error)
);

export const authAPI = {
  register: (data) => api.post('/auth/register', data),
  login: (data) => api.post('/auth/login', data),
};

export const jobAPI = {
  createJob: (data) => api.post('/jobs/create', data),
  getJobs: () => api.get('/jobs/'),
  getJob: (jobId) => api.get(`/jobs/${jobId}`),
};

export const resumeAPI = {
  uploadResume: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post('/resumes/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },
  screenResume: (data) => api.post('/resumes/screen', data),
  getMyResumes: () => api.get('/resumes/my-resumes'),
  getScreeningResults: (resumeId) => api.get(`/resumes/screening-results/${resumeId}`),
};

export default api;
