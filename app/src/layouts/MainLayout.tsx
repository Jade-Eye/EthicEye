/*
=========================================================
Application Layout
=========================================================
*/

import Sidebar from "../components/Sidebar";

interface Props {

    children: React.ReactNode;
}

export default function MainLayout(
    {
        children
    }: Props
) {

    return (

        <>
            <Sidebar />

            <main
                style={{
                    marginLeft: "260px",
                    padding: "30px"
                }}
            >
                {children}
            </main>
        </>
    );
}