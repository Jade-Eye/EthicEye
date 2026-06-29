/*
=========================================================
Label Class Service
=========================================================
*/

import api from "./api";

import type { LabelClass } from "../types/LabelClass";

import type { LabelClassUpdate } from "../types/LabelClassUpdate";


export async function getLabelClasses()
: Promise<LabelClass[]> {

    const response =
        await api.get(
            "/api/label-classes"
        );

    return response.data;
}
/*
=========================================================
Update Label
=========================================================
*/

/*
=========================================================
Update Label
=========================================================
*/

export async function updateLabel(
    labelId: number,
    data: LabelClassUpdate
): Promise<LabelClass> {

    const response =
        await api.put(
            `/api/label-classes/${labelId}`,
            data
        );

    return response.data;
}