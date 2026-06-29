/*
=========================================================
Bounding Box Canvas

Purpose
-------
Displays an image and allows users to draw
YOLO bounding boxes using the mouse.

Workflow
--------
Mouse Down
    ↓
Start Drawing

Mouse Move
    ↓
Live Rectangle Preview

Mouse Up
    ↓
Bounding Box Completed

Coordinates
    ↓
Returned to parent component

Future Enhancements
-------------------
✓ Multiple bounding boxes
✓ Edit existing boxes
✓ Delete boxes
✓ Zoom
✓ Pan
✓ Polygon annotations
=========================================================
*/
import type { FrameAnnotation } from "../types/FrameAnnotation";
import type { LabelClass } from "../types/LabelClass";
import { useRef } from "react";
import { useState } from "react";


interface BoundingBoxCanvasProps {

    /*
    -----------------------------------------------------
    Image URL
    -----------------------------------------------------
    */
    imageUrl: string;
    existingBoxes: FrameAnnotation[];
    labels: LabelClass[];

    /*
    -----------------------------------------------------
    Callback

    Returns:

    xmin
    ymin
    xmax
    ymax
    -----------------------------------------------------
    */
    onBoxCreated: (
        xmin: number,
        ymin: number,
        xmax: number,
        ymax: number
    ) => void;
}

export default function BoundingBoxCanvas({imageUrl,existingBoxes,labels, onBoxCreated }: BoundingBoxCanvasProps) {

    /*
    =====================================================
    References
    =====================================================
    */

    const imageContainerRef =
        useRef<HTMLDivElement>(null);

    /*
    =====================================================
    Drawing State
    =====================================================
    */

    const [isDrawing,
        setIsDrawing] = useState(false);

    const [startX,
        setStartX] = useState(0);

    const [startY,
        setStartY] = useState(0);

    const [endX,
        setEndX] = useState(0);

    const [endY,
        setEndY] = useState(0);

    

    

    /*
    =====================================================
    Mouse Down
    =====================================================
    */

    function handleMouseDown(
        event: React.MouseEvent<HTMLDivElement>
    ) {

        if (!imageContainerRef.current) {
            return;
        }

        const rect =
            imageContainerRef.current
                .getBoundingClientRect();

        const x =
            event.clientX - rect.left;

        const y =
            event.clientY - rect.top;

        setStartX(x);
        setStartY(y);

        setEndX(x);
        setEndY(y);

        setIsDrawing(true);
    }

    /*
    =====================================================
    Mouse Move
    =====================================================
    */

    function handleMouseMove(
        event: React.MouseEvent<HTMLDivElement>
    ) {

        if (!isDrawing) {
            return;
        }

        if (!imageContainerRef.current) {
            return;
        }

        const rect =
            imageContainerRef.current
                .getBoundingClientRect();

        const x =
            event.clientX - rect.left;

        const y =
            event.clientY - rect.top;

        setEndX(x);
        setEndY(y);
    }

    /*
    =====================================================
    Mouse Up
    =====================================================
    */

    function handleMouseUp() {

        setIsDrawing(false);

        /*
        -------------------------------------------------
        Normalize coordinates

        Allows dragging in any direction.
        -------------------------------------------------
        */

        const xmin =
            Math.min(startX, endX);

        const ymin =
            Math.min(startY, endY);

        const xmax =
            Math.max(startX, endX);

        const ymax =
            Math.max(startY, endY);

        /*
        -------------------------------------------------
        Send coordinates to parent page
        -------------------------------------------------
        */

        onBoxCreated(
            Math.round(xmin),
            Math.round(ymin),
            Math.round(xmax),
            Math.round(ymax)
        );

        console.log(
            "BOUNDING BOX:",
            xmin,
            ymin,
            xmax,
            ymax
        );
    }

    /*
    =====================================================
    Rectangle Display Values
    =====================================================
    */

    const rectangleLeft =
        Math.min(startX, endX);

    const rectangleTop =
        Math.min(startY, endY);

    const rectangleWidth =
        Math.abs(endX - startX);

    const rectangleHeight =
        Math.abs(endY - startY);

    /*
    =====================================================
    UI
    =====================================================
    */
   

    return (

        <div>

            <h3>
                Draw Bounding Box
            </h3>

            <div
                ref={imageContainerRef}
                onMouseDown={
                    handleMouseDown
                }
                onMouseMove={
                    handleMouseMove
                }
                onMouseUp={
                    handleMouseUp
                }
                style={{
                    position: "relative",
                    display: "inline-block",
                    cursor: "crosshair",
                    border:
                        "2px solid #444"
                }}
            >

                {/* -------------------------------------
                    Image
                -------------------------------------- */}

                <img
                    src={imageUrl}
                    alt="Annotation Frame"
                    style={{
                        display: "block",
                        maxWidth: "100%",
                        userSelect: "none"
                    }}
                    draggable={false}
                />
                {
    existingBoxes.map(
        (
            box
        ) => {

            const label =
                labels.find(
                    l =>
                    l.id ===
                    box.labelclassid
                );

            return (

                <div
                    key={box.id}
                    style={{

                        position:
                            "absolute",

                        left:
                            box.bbox_xmin,

                        top:
                            box.bbox_ymin,

                        width:
                            (box.bbox_xmax -
                            box.bbox_xmin),

                        height:
                            (box.bbox_ymax -
                            box.bbox_ymin),

                        border:
                            `2px solid ${
                                label?.color ??
                                "#FF0000"
                            }`,

                        pointerEvents:
                            "none"
                    }}
                >

                    <div
                        style={{
                            background:
                                label?.color ??
                                "#FF0000",

                            color:
                                "white",

                            fontSize:
                                "12px",

                            padding:
                                "2px 4px"
                        }}
                    >
                        {
                            label?.name
                        }
                    </div>

                </div>
            );
        }
    )
}

                {/* -------------------------------------
                    Bounding Box Preview
                -------------------------------------- */}

                {
                    (
                        isDrawing ||
                        rectangleWidth > 0
                    ) && (

                        <div
                            style={{
                                position:
                                    "absolute",

                                left:
                                    rectangleLeft,

                                top:
                                    rectangleTop,

                                width:
                                    rectangleWidth,

                                height:
                                    rectangleHeight,

                                border:
                                    "2px solid red",

                                background:
                                    "rgba(255,0,0,0.15)",

                                pointerEvents:
                                    "none"
                            }}
                        />

                    )
                }

            </div>

            {/* -----------------------------------------
                Coordinate Display
            ------------------------------------------ */}

            <div
                style={{
                    marginTop: "10px"
                }}
            >

                <strong>
                    Current Box:
                </strong>

                <br />

                X1: {Math.min(startX, endX)}

                {" | "}

                Y1: {Math.min(startY, endY)}

                {" | "}

                X2: {Math.max(startX, endX)}

                {" | "}

                Y2: {Math.max(startY, endY)}

            </div>

        </div>
    );
}

/*
=========================================================
Developed for EthicEye

Next Version
------------
Multiple Boxes

boxes[]
    ↓
Render All Boxes
    ↓
Select Label Per Box
    ↓
Edit/Delete

This will make the studio comparable to:
    - LabelImg
    - CVAT
    - Roboflow Annotate
=========================================================
*/