/*
---------------------------------------------------------
Axios Configuration

All backend requests go through here.

Backend:
http://localhost:8000
---------------------------------------------------------
*/

import axios from "axios";

const api = axios.create({
    baseURL: "http://127.0.0.1:8001"
});

export default api;