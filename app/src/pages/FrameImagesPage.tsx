/*
=========================================================
Frame Images Page

Purpose
-------
Displays all extracted frame images from the backend.

Data Source
-----------
GET /api/frame-images

Workflow
--------
FastAPI
    ↓
FrameImage records
    ↓
React fetches data
    ↓
Display image gallery

Future Enhancements
-------------------
1. Filter by Dataset Version
2. Filter by Annotation Status
3. Pagination
4. Frame Selection
5. Annotation Studio Navigation
6. Bulk Operations
=========================================================
*/

import { useEffect } from "react";
import { useState } from "react";

import type {
    FrameImage
} from "../types/FrameImage";

import {
    getFrames
} from "../services/frameImageService";

export default function FrameImagesPage() {

    /*
    -----------------------------------------------------
    State
    -----------------------------------------------------
    */

    const [frames, setFrames] = useState<
        FrameImage[]
    >([]);

    const [loading, setLoading] =
        useState<boolean>(true);

    const [error, setError] =
        useState<string>("");

    /*
    -----------------------------------------------------
    Load Frames
    -----------------------------------------------------
    */

    useEffect(() => {

        async function loadFrames() {

            try {

                /*
                -----------------------------------------
                Fetch all frame images
                -----------------------------------------
                */

                const data =
                    await getFrames();

                console.log(
                    "FRAME DATA:",
                    data
                );

                setFrames(data);
            }
            catch (err) {

                console.error(
                    "Failed to load frames",
                    err
                );

                setError(
                    "Unable to load frame images."
                );
            }
            finally {

                setLoading(false);
            }
        }

        loadFrames();

    }, []);

    /*
    -----------------------------------------------------
    Loading State
    -----------------------------------------------------
    */

    if (loading) {

        return (

            <div
                style={{
                    padding: "20px"
                }}
            >
                <h2>
                    Loading Frames...
                </h2>
            </div>
        );
    }

    /*
    -----------------------------------------------------
    Error State
    -----------------------------------------------------
    */

    if (error) {

        return (

            <div
                style={{
                    padding: "20px",
                    color: "red"
                }}
            >
                <h2>
                    {error}
                </h2>
            </div>
        );
    }

    /*
    -----------------------------------------------------
    Main UI
    -----------------------------------------------------
    */

    return (

        <div
            style={{
                padding: "20px"
            }}
        >

            {/* =======================================
                Page Header
            ======================================= */}

            <h1>
                Extracted Frames
            </h1>

            <p>
                Total Frames:
                {" "}
                <strong>
                    {frames.length}
                </strong>
            </p>

            <hr />

            {/* =======================================
                Empty State
            ======================================= */}

            {
                frames.length === 0 && (

                    <div>

                        <h3>
                            No Frames Found
                        </h3>

                        <p>
                            Run frame extraction first.
                        </p>

                    </div>
                )
            }

            {/* =======================================
                Frame Gallery
            ======================================= */}

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(auto-fill, minmax(450px, 1fr))",
                    gap: "20px"
                }}
            >

                {
                    frames.map((frame) => {

                        /*
                        ---------------------------------
                        Convert Windows path to URL

                        Database:

                        ..\storage\extracted_frames\...

                        Browser:

                        http://127.0.0.1:8001/storage/extracted_frames/...
                        ---------------------------------
                        */

                        const imageUrl =
                            "http://127.0.0.1:8001/" +
                            frame.filepath
                                .replace("..\\", "")
                                .replaceAll("\\", "/");

                        return (

                            <div
                                key={frame.id}
                                style={{
                                    border:
                                        "1px solid #ccc",

                                    borderRadius:
                                        "10px",

                                    padding:
                                        "15px",

                                    backgroundColor:
                                        "#ffffff",

                                    boxShadow:
                                        "0 2px 5px rgba(0,0,0,0.1)"
                                }}
                            >

                                {/* ---------------------
                                   Frame Metadata
                                ---------------------- */}

                                <h3>
                                    {frame.filename}
                                </h3>

                                <p>
                                    <strong>
                                        Frame ID:
                                    </strong>
                                    {" "}
                                    {frame.id}
                                </p>

                                <p>
                                    <strong>
                                        Width:
                                    </strong>
                                    {" "}
                                    {frame.width}
                                </p>

                                <p>
                                    <strong>
                                        Height:
                                    </strong>
                                    {" "}
                                    {frame.height}
                                </p>

                                <p>
                                    <strong>
                                        Status:
                                    </strong>
                                    {" "}
                                    {
                                        frame.annotationstatus
                                    }
                                </p>

                                {/* ---------------------
                                   Open Original Image
                                ---------------------- */}

                                <a
                                    href={imageUrl}
                                    target="_blank"
                                    rel="noreferrer"
                                >
                                    Open Original Image
                                </a>

                                <br />
                                <br />

                                {/* ---------------------
                                   Thumbnail
                                ---------------------- */}

                                <img
                                    src={imageUrl}
                                    alt={
                                        frame.filename
                                    }
                                    style={{
                                        width: "100%",
                                        maxHeight:
                                            "350px",

                                        objectFit:
                                            "contain",

                                        border:
                                            "1px solid #ddd"
                                    }}
                                    onError={() => {

                                        console.error(
                                            "Image failed to load:",
                                            imageUrl
                                        );
                                    }}
                                />

                            </div>
                        );
                    })
                }

            </div>

        </div>
    );
}

/*
=========================================================
Developed for EthicEye

Future Integration
------------------
Annotation Studio
YOLO Dataset Export
Training Jobs
Inference Testing
Model Management
=========================================================
*/