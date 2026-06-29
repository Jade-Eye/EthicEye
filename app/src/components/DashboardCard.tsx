/*
=========================================================
Statistics Card
=========================================================
*/

import "./DashboardCard.css";

interface Props {

    title: string;

    value: string;
}

export default function DashboardCard(
    {
        title,
        value
    }: Props
) {

    return (

        <div className="card">

            <h4>
                {title}
            </h4>

            <h2>
                {value}
            </h2>

        </div>
    );
}