import Cookies from 'js-cookie';

const TOKEN_KEY = 'token';
const USER_ID_KEY = 'user_id';
const ROLE_KEY = 'role';

export const setAuthToken = (token, userId, role) => {
  try {
    Cookies.set(TOKEN_KEY, token, { expires: 7 });
    Cookies.set(USER_ID_KEY, userId, { expires: 7 });
    Cookies.set(ROLE_KEY, role, { expires: 7 });
    if (typeof window !== 'undefined') {
      localStorage.setItem(TOKEN_KEY, token);
      localStorage.setItem(USER_ID_KEY, userId);
      localStorage.setItem(ROLE_KEY, role);
    }
  } catch (e) {
    console.error('Error setting auth token:', e);
  }
};

export const getAuthToken = () => {
  const cookie = Cookies.get(TOKEN_KEY);
  if (cookie) return cookie;
  if (typeof window !== 'undefined') return localStorage.getItem(TOKEN_KEY);
  return null;
};

export const getUserId = () => {
  const cookie = Cookies.get(USER_ID_KEY);
  if (cookie) return cookie;
  if (typeof window !== 'undefined') return localStorage.getItem(USER_ID_KEY);
  return null;
};

export const getRole = () => {
  const cookie = Cookies.get(ROLE_KEY);
  if (cookie) return cookie;
  if (typeof window !== 'undefined') return localStorage.getItem(ROLE_KEY);
  return null;
};

export const clearAuth = () => {
  Cookies.remove(TOKEN_KEY);
  Cookies.remove(USER_ID_KEY);
  Cookies.remove(ROLE_KEY);
  if (typeof window !== 'undefined') {
    localStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(USER_ID_KEY);
    localStorage.removeItem(ROLE_KEY);
  }
};

export const isAuthenticated = () => {
  const cookie = Cookies.get(TOKEN_KEY);
  if (cookie) return true;
  if (typeof window !== 'undefined') return !!localStorage.getItem(TOKEN_KEY);
  return false;
};

export const isInterviewer = () => {
  const role = Cookies.get(ROLE_KEY) || (typeof window !== 'undefined' ? localStorage.getItem(ROLE_KEY) : null);
  return role === 'interviewer';
};

export const isInterviewee = () => {
  const role = Cookies.get(ROLE_KEY) || (typeof window !== 'undefined' ? localStorage.getItem(ROLE_KEY) : null);
  return role === 'interviewee';
};
