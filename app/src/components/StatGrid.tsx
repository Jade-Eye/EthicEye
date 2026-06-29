/*
=========================================================
Statistics Grid
=========================================================
*/

import DashboardCard from "./DashboardCard";

export default function StatGrid() {

    return (

        <div className="stats-grid">

            <DashboardCard
                title="Datasets"
                value="1"
            />

            <DashboardCard
                title="Videos"
                value="1"
            />

            <DashboardCard
                title="Frames"
                value="10"
            />

            <DashboardCard
                title="Annotations"
                value="1"
            />

        </div>
    );
}