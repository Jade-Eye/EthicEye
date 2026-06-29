/*
=========================================================
Dashboard Page
=========================================================
*/

import { useEffect } from "react";
import { useState } from "react";

import type {
    DashboardStatistics
}
from "../types/DashboardStatistics";

import {
    getDashboardStatistics
}
from "../services/dashboardService";

export default function DashboardPage() {

    const [
        statistics,
        setStatistics
    ] = useState<
        DashboardStatistics | null
    >(null);

    const [
        loading,
        setLoading
    ] = useState(true);

    useEffect(() => {

        async function loadStatistics() {

            try {

                const data =
                    await getDashboardStatistics();

                setStatistics(
                    data
                );
            }
            catch (error) {

                console.error(
                    "Dashboard Error:",error
                );
            }
            finally {

                setLoading(
                    false
                );
            }
        }

        loadStatistics();

    }, []);

    if (loading) {

        return (
            <div>
                Loading Dashboard...
            </div>
        );
    }

    if (!statistics) {

        return (
            <div>
                Failed to load dashboard.
            </div>
        );
    }

    return (

        <div>

            <h1>
                EthicEye Dashboard
            </h1>

            <hr />

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(3, 1fr)",
                    gap: "20px"
                }}
            >

                <Card
                    title="Categories"
                    value={
                        statistics.categories
                    }
                />

                <Card
                    title="Datasets"
                    value={
                        statistics.datasets
                    }
                />

                <Card
                    title="Dataset Versions"
                    value={
                        statistics.datasetversions
                    }
                />

                <Card
                    title="Videos"
                    value={
                        statistics.videos
                    }
                />

                <Card
                    title="Frames"
                    value={
                        statistics.frames
                    }
                />

                <Card
                    title="Annotations"
                    value={
                        statistics.annotations
                    }
                />

                <Card
                    title="Training Jobs"
                    value={
                        statistics.trainingjobs
                    }
                />

            </div>

        </div>
    );
}

/*
=========================================================
Dashboard Card Component
=========================================================
*/

interface CardProps {

    title: string;

    value: number;
}

function Card({
    title,
    value
}: CardProps) {

    return (

        <div
            style={{
                border:
                    "1px solid #ccc",

                borderRadius:
                    "10px",

                padding:
                    "20px"
            }}
        >

            <h3>
                {title}
            </h3>

            <h1>
                {value}
            </h1>

        </div>
    );
}