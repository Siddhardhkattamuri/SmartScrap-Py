import api from './axios';

export const getEWasteRequests = async () => {
  const response = await api.get('/ewaste-requests/');
  return response.data;
};

export const createEWasteRequest = async (formData) => {
  const response = await api.post('/ewaste-requests/', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
};

export const getEWasteRequest = async (id) => {
  const response = await api.get(`/ewaste-requests/${id}/`);
  return response.data;
};

export const updateEWasteRequest = async (id, data) => {
  const response = await api.patch(`/ewaste-requests/${id}/`, data);
  return response.data;
};

export const deleteEWasteRequest = async (id) => {
  const response = await api.delete(`/ewaste-requests/${id}/`);
  return response.data;
};

export const getAdminRequests = async (status = 'Pending') => {
  const response = await api.get(`/admin/requests/?status=${status}`);
  return response.data;
};



