/*
---------------------------------------------------------
Frame Service

Communicates with Frame APIs.
---------------------------------------------------------
*/

import api from "./api";
import type { FrameImage } from "../types/FrameImage";

/*
---------------------------------------------------------
Get all extracted frames
---------------------------------------------------------
*/
export async function getFrames(): Promise<FrameImage[]> {

    const response = await api.get(
        "/api/frame-images"
    );

    return response.data;
}