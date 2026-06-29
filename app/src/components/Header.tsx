/*
=========================================================
Dashboard Header
=========================================================
*/

import "./Header.css";

export default function Header() {

    return (

        <header className="header">

            <div>

                <h2>
                    Welcome Back 👋
                </h2>

                <p>
                    EthicEye AI Surveillance Platform
                </p>

            </div>

            <input
                placeholder="Search..."
            />

        </header>
    );
}