/*
=========================================================
Frame Image Type

Matches:

GET /api/frame-images
=========================================================
*/

export interface FrameImage {

    id: number;

    frameextractionjobid: number;

    filename: string;

    filepath: string;

    width: number;

    height: number;

    annotationstatus: string;
}