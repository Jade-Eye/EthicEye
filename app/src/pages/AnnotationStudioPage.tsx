/*
=========================================================
Annotation Studio Page

Purpose
-------
Allows users to:

1. Select a frame image
2. Select a label class
3. Draw bounding boxes
4. Save annotations

Current Features
----------------
✓ Frame Selection
✓ Label Selection
✓ Bounding Box Drawing
✓ Save Annotation

Future Features
---------------
✓ Load Existing Annotations
✓ Delete Annotation
✓ Edit Annotation
✓ Multiple Boxes
✓ Zoom / Pan
=========================================================
*/

import { useEffect } from "react";
import { useState } from "react";

import type { FrameImage } from "../types/FrameImage";

import type { LabelClass } from "../types/LabelClass";

import { getFrames } from "../services/frameImageService";

import { getLabelClasses } from "../services/labelClassService";

import { createAnnotation, getAnnotationsByFrame,deleteAnnotation } from "../services/annotationService";

import BoundingBoxCanvas from "../components/BoundingBoxCanvas";

import type { FrameAnnotation } from "../types/FrameAnnotation";


export default function AnnotationStudioPage() {

    /*
    =====================================================
    State
    =====================================================
    */

    const [frames, setFrames] =
        useState<FrameImage[]>([]);

    const [labels, setLabels] =
        useState<LabelClass[]>([]);

    const [selectedFrame,
        setSelectedFrame] =
        useState<FrameImage | null>(null);

    const [selectedLabel,
        setSelectedLabel] =
        useState<number>(0);

    const [loading,
        setLoading] =
        useState(true);
    
    const [annotations,setAnnotations]=useState<FrameAnnotation[]>([]);
    

    /*
    =====================================================
    Bounding Box Coordinates
    =====================================================
    */

    const [xmin, setXmin] =
        useState(0);

    const [ymin, setYmin] =
        useState(0);

    const [xmax, setXmax] =
        useState(0);

    const [ymax, setYmax] =
        useState(0);



    

    /*
    =====================================================
    load Annotation
    =====================================================    
    */
   async function loadAnnotations(frameId:number) 
   {
      try
      {
         const data= await getAnnotationsByFrame(frameId);
         setAnnotations(data);
      }
      catch(error)
      {
            console.error(error);
      }
   }

    /*
    =====================================================
    Load Initial Data
    =====================================================
    */

    useEffect(() => {

        async function loadData() {

            try {

                /*
                -----------------------------------------
                Load Frames
                -----------------------------------------
                */

                const frameData =
                    await getFrames();

                setFrames(
                    frameData
                );

                if (
                    frameData.length > 0
                ) {

                    setSelectedFrame(
                        frameData[0]
                    );

                    await loadAnnotations(frameData[0].id);
                }

                /*
                -----------------------------------------
                Load Labels
                -----------------------------------------
                */

                const labelData =
                    await getLabelClasses();

                setLabels(
                    labelData
                );

                if (
                    labelData.length > 0
                ) {

                    setSelectedLabel(
                        labelData[0].id
                    );
                }

            }
            catch (error) {

                console.error(
                    error
                );
            }
            finally {

                setLoading(
                    false
                );
            }
        }

        loadData();

    }, []);

    /*
    =====================================================
    Save Annotation
    =====================================================    
    */
    async function saveAnnotation() {

        if (
            !selectedFrame
        ) {

            alert(
                "Select a frame first."
            );

            return;
        }

        try {

            await createAnnotation({

                frameimageid:
                    selectedFrame.id,

                labelclassid:
                    selectedLabel,

                bbox_xmin:
                    xmin,

                bbox_ymin:
                    ymin,

                bbox_xmax:
                    xmax,

                bbox_ymax:
                    ymax

            });

            alert(
                "Annotation Saved Successfully"
            );

        }
        catch (error) {

            console.error(
                error
            );

            alert(
                "Failed to save annotation."
            );
        }
    }

    /*
    =========================================================
    Delete Annotation
    =========================================================
    */

    async function handleDeleteAnnotation( annotationId: number ) 
    {

        if (
            !selectedFrame
        ) {
            return;
        }

        const confirmed =
            window.confirm(
                "Delete this annotation?"
            );

        if (!confirmed) {
            return;
        }

        try {

            await deleteAnnotation(
                annotationId
            );

            await loadAnnotations(
                selectedFrame.id
            );

        }
        catch (error) {

            console.error(error);

            alert(
                "Failed to delete annotation."
            );
        }
    }

    




    /*
    =====================================================
    Loading
    =====================================================
    */

    if (loading) {

        return (

            <div>
                Loading Annotation Studio...
            </div>
        );
    }

    /*
    =====================================================
    Build Image URL
    =====================================================
    */

    const imageUrl =
        selectedFrame
            ? (
                "http://127.0.0.1:8001/" +
                selectedFrame.filepath
                    .replace("..\\", "")
                    .replaceAll("\\", "/")
            )
            : "";

    /*
    =====================================================
    UI
    =====================================================
    */

    return (
        <div
            style={{
                padding: "20px"
            }}
        >

            <h1>
                Annotation Studio
            </h1>

            <hr />

            <div
                style={{
                    display: "flex",
                    gap: "20px"
                }}
            >

                {/* =====================================
                    LEFT PANEL
                ===================================== */}

                <div
                    style={{
                        width: "300px",
                        border:
                            "1px solid #ccc",
                        padding: "10px",
                        overflowY: "auto",
                        maxHeight:
                            "700px"
                    }}
                >

                    <h3>
                        Frames
                    </h3>

                    {

                        frames.map(
                            (
                                frame
                            ) => (

                                <button
                                    key={
                                        frame.id
                                    }
                                    style={{
                                        width:
                                            "100%",
                                        marginBottom:
                                            "5px"
                                    }}
                                    onClick={() => {

                                        setSelectedFrame(
                                            frame
                                        );
                                        loadAnnotations(frame.id)

                                    }}
                                >
                                    {
                                        frame.filename
                                    }
                                </button>

                            )
                        )

                    }

                </div>

                {/* =====================================
                    RIGHT PANEL
                ===================================== */}

                <div
                    style={{
                        flex: 1
                    }}
                >

                    {/* ---------------------------------
                        Label Class
                    --------------------------------- */}

                    <label>
                        Label Class
                    </label>

                    <br />

                    <select
                        value={
                            selectedLabel
                        }
                        onChange={(
                            e
                        ) =>
                            setSelectedLabel(
                                Number(
                                    e.target.value
                                )
                            )
                        }
                    >

                        {

                            labels.map(
                                (
                                    label
                                ) => (

                                    <option
                                        key={
                                            label.id
                                        }
                                        value={
                                            label.id
                                        }
                                    >
                                        {
                                            label.name
                                        }
                                    </option>

                                )
                            )

                        }

                    </select>

                    <br />
                    <br />

                    {/* ---------------------------------
                        Bounding Box Canvas
                    --------------------------------- */}

                    {

                        selectedFrame && (

                            <BoundingBoxCanvas

                                imageUrl={ imageUrl }

                                existingBoxes={annotations}
                                labels={labels}

                                onBoxCreated={(
                                    xmin,
                                    ymin,
                                    xmax,
                                    ymax
                                ) => {

                                    setXmin(
                                        xmin
                                    );

                                    setYmin(
                                        ymin
                                    );

                                    setXmax(
                                        xmax
                                    );

                                    setYmax(
                                        ymax
                                    );
                                }}
                            />

                        )

                    }

                    <br />

                    {/* ---------------------------------
                        Coordinates
                    --------------------------------- */}

                    <h3>
                        Selected Coordinates
                    </h3>

                    <p>
                        X Min: {xmin}
                    </p>

                    <p>
                        Y Min: {ymin}
                    </p>

                    <p>
                        X Max: {xmax}
                    </p>

                    <p>
                        Y Max: {ymax}
                    </p>

                    <br />

                    {/* ---------------------------------
                        Save
                    --------------------------------- */}

                    <button onClick={ saveAnnotation } > Save Annotation </button>
                    <hr />

                    <h2>
                        Existing Annotations
                    </h2>

                    {
                        annotations.length === 0 && (

                            <p>
                                No annotations found.
                            </p>
                        )
                    }

                    {
                        annotations.map(
                            (
                                annotation
                            ) => {

                                const label =
                                    labels.find(
                                        l =>
                                        l.id ===
                                        annotation.labelclassid
                                    );

                                return (

                                    <div
                                        key={
                                            annotation.id
                                        }
                                        style={{
                                            border:
                                                "1px solid #ccc",

                                            padding:
                                                "10px",

                                            marginTop:
                                                "10px"
                                        }}
                                    >

                                        <strong>
                                            {
                                                label?.name
                                            }
                                        </strong>

                                        <br />

                                        X1:
                                        {
                                            annotation.bbox_xmin
                                        }

                                        {" | "}

                                        Y1:
                                        {
                                            annotation.bbox_ymin
                                        }

                                        {" | "}

                                        X2:
                                        {
                                            annotation.bbox_xmax
                                        }

                                        {" | "}

                                        Y2:
                                        {
                                            annotation.bbox_ymax
                                        }
                                        <br />

                                        <button onClick={() => handleDeleteAnnotation(annotation.id)} style={{marginTop: "10px"}}>
                                            Delete Annotation
                                        </button>

                                    </div>

                                );
                            }
                        )
                    }
                </div>

            </div>

        </div>
    );
}

/*
=========================================================
Developed for EthicEye
=========================================================
*/