/*
=========================================================
Application Root
=========================================================
*/

import {
    BrowserRouter,
    Routes,
    Route
}
from "react-router-dom";

import MainLayout
from "./layouts/MainLayout";

import DashboardPage
from "./pages/DashboardPage";

import FrameImagesPage
from "./pages/FrameImagesPage";

import AnnotationStudioPage
from "./pages/AnnotationStudioPage";

function App() {

    return (

        <BrowserRouter>

            <MainLayout>

                <Routes>

                    <Route
                        path="/"
                        element={
                            <DashboardPage />
                        }
                    />

                    <Route
                        path="/frames"
                        element={
                            <FrameImagesPage />
                        }
                    />

                    <Route
                        path="/annotation-studio"
                        element={
                            <AnnotationStudioPage />
                        }
                    />

                </Routes>

            </MainLayout>

        </BrowserRouter>
    );
}

export default App;