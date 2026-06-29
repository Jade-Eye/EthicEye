/*
=========================================================
Frame Annotation

Represents a single YOLO bounding box.
=========================================================
*/

export interface FrameAnnotation {

    id: number;

    frameimageid: number;

    labelclassid: number;

    bbox_xmin: number;

    bbox_ymin: number;

    bbox_xmax: number;

    bbox_ymax: number;
}