import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

export const debugError = async (error) => {
  const response = await axios.post(
    `${API_URL}/debug`,
    {
      error: error,
    }
  );

  return response.data;
};