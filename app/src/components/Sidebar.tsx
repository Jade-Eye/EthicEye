/*
=========================================================
Sidebar Navigation

Professional AI Platform Navigation
=========================================================
*/

import { Link }
from "react-router-dom";

import {
    FaHome,
    FaDatabase,
    FaVideo,
    FaImages,
    FaTags,
    FaBrain,
    FaChartBar,
    FaCog
}
from "react-icons/fa";

import "./Sidebar.css";

export default function Sidebar() {

    return (

        <aside className="sidebar">

            <div className="logo">

                <h1>
                    EthicEye
                </h1>

                <span>
                    AI Studio
                </span>

            </div>

            <nav>

                <Link to="/">
                    <FaHome />
                    Dashboard
                </Link>

                <Link to="/datasets">
                    <FaDatabase />
                    Datasets
                </Link>

                <Link to="/videos">
                    <FaVideo />
                    Videos
                </Link>

                <Link to="/frames">
                    <FaImages />
                    Frames
                </Link>

                <Link to="/annotation-studio">
                    <FaTags />
                    Annotation Studio
                </Link>

                <Link to="/training">
                    <FaBrain />
                    Training
                </Link>

                <Link to="/analytics">
                    <FaChartBar />
                    Analytics
                </Link>

                <Link to="/settings">
                    <FaCog />
                    Settings
                </Link>

            </nav>

        </aside>
    );
}