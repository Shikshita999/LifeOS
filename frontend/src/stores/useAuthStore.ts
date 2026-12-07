import { create } from 'zustand';
import api from '../utils/api';
import { LoginRequest, SignupRequest, JwtResponse, User } from '../types';

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;
  login: (credentials: LoginRequest) => Promise<boolean>;
  register: (userDetails: SignupRequest) => Promise<boolean>;
  logout: () => Promise<void>;
  clearError: () => void;
}

export const useAuthStore = create<AuthState>((set) => {
  // Initialize state from session storage
  const storedUser = sessionStorage.getItem('user');
  const storedToken = sessionStorage.getItem('token');

  return {
    user: storedUser ? JSON.parse(storedUser) : null,
    token: storedToken,
    isAuthenticated: !!storedToken,
    isLoading: false,
    error: null,

    login: async (credentials) => {
      set({ isLoading: true, error: null });
      try {
        const response = await api.post<JwtResponse>('/auth/signin', credentials);
        const { accessToken, refreshToken, id, username, email, role } = response.data;
        
        const userData: User = { id, username, email, role };

        sessionStorage.setItem('token', accessToken);
        sessionStorage.setItem('refreshToken', refreshToken);
        sessionStorage.setItem('user', JSON.stringify(userData));

        set({
          user: userData,
          token: accessToken,
          isAuthenticated: true,
          isLoading: false,
        });
        return true;
      } catch (err: any) {
        let errorMsg = 'Invalid username or password.';
        if (err.code === 'ECONNABORTED' || err.message?.includes('timeout')) {
          errorMsg = 'Connection timed out. Server is taking time to wake up. Please try again.';
        } else if (!err.response) {
          errorMsg = 'Cannot reach backend server. Free instance may be waking up. Please retry in a few seconds.';
        } else if (err.response?.data?.message) {
          errorMsg = err.response.data.message;
        }

        set({
          error: errorMsg,
          isLoading: false,
        });
        return false;
      }
    },

    register: async (userDetails) => {
      set({ isLoading: true, error: null });
      try {
        await api.post('/auth/signup', userDetails);
        set({ isLoading: false });
        return true;
      } catch (err: any) {
        let errorMsg = 'Registration failed. Try again.';
        if (err.code === 'ECONNABORTED' || err.message?.includes('timeout')) {
          errorMsg = 'Connection timed out. Server is taking time to wake up. Please try again.';
        } else if (!err.response) {
          errorMsg = 'Cannot reach backend server. Free instance may be waking up. Please retry in a few seconds.';
        } else if (err.response?.data?.message) {
          errorMsg = err.response.data.message;
        }

        set({
          error: errorMsg,
          isLoading: false,
        });
        return false;
      }
    },

    logout: async () => {
      set({ isLoading: true });
      try {
        await api.post('/auth/signout');
      } catch (e) {
        // Safe to ignore, clean session storage anyway
      } finally {
        sessionStorage.clear();
        set({
          user: null,
          token: null,
          isAuthenticated: false,
          isLoading: false,
        });
      }
    },

    clearError: () => set({ error: null }),
  };
});
