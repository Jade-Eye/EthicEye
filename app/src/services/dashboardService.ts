/*
=========================================================
Dashboard Service
=========================================================
*/

import api from "./api";

import type {
    DashboardStatistics
}
from "../types/DashboardStatistics";

export async function getDashboardStatistics()
: Promise<DashboardStatistics> {

    const response =
        await api.get(
            "/api/dashboard/statistics"
        );

    return response.data;
}