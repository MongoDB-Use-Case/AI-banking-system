import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

api.interceptors.response.use(
  (response) => {
    console.log("=== AXIOS RESPONSE ===");
    console.log(response.data);
    return response;
  },
  (error) => {
    console.log("=== AXIOS ERROR ===");
    console.log(error);
    return Promise.reject(error);
  }
);

export default api;