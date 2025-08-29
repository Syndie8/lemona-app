import { create } from 'zustand';
import * as SecureStore from 'expo-secure-store';
import apiClient from '../api/client';

interface AuthState {
  user: any | null;
  token: string | null;
  isLoading: boolean;
  login: (email: string, password: string) => Promise<void>;
  signup: (email: string, password: string, householdSize: number) => Promise<void>;
  logout: () => Promise<void>;
  loadToken: () => Promise<void>;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  token: null,
  isLoading: false,
  
  login: async (email: string, password: string) => {
    set({ isLoading: true });
    try {
      const response = await apiClient.post('/auth/login', { email, password });
      const { access_token, user_id } = response.data;
      
      await SecureStore.setItemAsync('auth_token', access_token);
      set({ token: access_token, user: { id: user_id }, isLoading: false });
    } catch (error) {
      set({ isLoading: false });
      throw error;
    }
  },
  
  signup: async (email: string, password: string, householdSize: number) => {
    set({ isLoading: true });
    try {
      const response = await apiClient.post('/auth/signup', {
        email,
        password,
        household_size: householdSize
      });
      const { access_token, user_id } = response.data;
      
      await SecureStore.setItemAsync('auth_token', access_token);
      set({ token: access_token, user: { id: user_id }, isLoading: false });
    } catch (error) {
      set({ isLoading: false });
      throw error;
    }
  },
  
  logout: async () => {
    await SecureStore.deleteItemAsync('auth_token');
    set({ user: null, token: null });
  },
  
  loadToken: async () => {
    const token = await SecureStore.getItemAsync('auth_token');
    if (token) {
      set({ token });
    }
  }
}));
