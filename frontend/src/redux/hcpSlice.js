import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import api from '../services/api';

export const fetchHCPs = createAsyncThunk(
  'hcps/fetchAll',
  async () => {
    const response = await api.get('/hcps');
    return response.data;
  }
);

export const createHCP = createAsyncThunk(
  'hcps/create',
  async (hcpData) => {
    const response = await api.post('/hcps', hcpData);
    return response.data;
  }
);

const hcpSlice = createSlice({
  name: 'hcps',
  initialState: {
    items: [],
    loading: false,
    error: null,
  },
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(fetchHCPs.pending, (state) => {
        state.loading = true;
      })
      .addCase(fetchHCPs.fulfilled, (state, action) => {
        state.loading = false;
        state.items = action.payload;
      })
      .addCase(fetchHCPs.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message;
      })
      .addCase(createHCP.fulfilled, (state, action) => {
        state.items.push(action.payload);
      });
  },
});

export default hcpSlice.reducer;
