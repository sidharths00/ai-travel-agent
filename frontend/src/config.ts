const API_BASE_URL = 'http://localhost:8002';

export const config = {
  endpoints: {
    chat: `${API_BASE_URL}/api/chat`,
    travel: {
      flights: `${API_BASE_URL}/api/travel/flights`,
      hotels: `${API_BASE_URL}/api/travel/hotels`,
    },
  },
};
