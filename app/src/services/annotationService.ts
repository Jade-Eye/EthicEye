/*
=========================================================
Annotation Service

Handles:

✓ Create Annotation
✓ Get Annotations By Frame
✓ Delete Annotation
=========================================================
*/

import api from "./api";

/*
=========================================================
Create Annotation
=========================================================
*/

export async function createAnnotation(
    annotation: {
        frameimageid: number;
        labelclassid: number;
        bbox_xmin: number;
        bbox_ymin: number;
        bbox_xmax: number;
        bbox_ymax: number;
    }
) {

    const response =
        await api.post(
            "/api/frame-annotations",
            annotation
        );

    return response.data;
}

/*
=========================================================
Get Frame Annotations
=========================================================
*/

export async function getAnnotationsByFrame(
    frameId: number
) {

    const response =
        await api.get(
            `/api/frame-annotations/frame/${frameId}`
        );

    return response.data;
}

/*
=========================================================
Delete Annotation
=========================================================
*/

export async function deleteAnnotation(
    annotationId: number
) {

    await api.delete(
        `/api/frame-annotations/${annotationId}`
    );
}