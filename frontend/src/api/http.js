import axios from "axios";

const http = axios.create({
  baseURL: "http://127.0.0.1:5000/api", // URL backend Flask
  headers: {
    "Content-Type": "application/json"
  }
});

// Interceptor para añadir JWT automáticamente
http.interceptors.request.use(config => {
  const token = localStorage.getItem("access_token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default http;
