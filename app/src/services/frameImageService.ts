/*
=========================================================
Frame Image Service
=========================================================
*/

import api from "./api";

import type {
    FrameImage
}
from "../types/FrameImage";

/*
=========================================================
Get All Frames
=========================================================
*/
export async function getFrames()
: Promise<FrameImage[]> {

    const response =
        await api.get(
            "/api/frame-images"
        );

    return response.data;
}