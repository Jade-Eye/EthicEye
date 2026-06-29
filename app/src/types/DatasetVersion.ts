/*
=========================================================
Dataset Version Type
=========================================================
*/

export interface DatasetVersion {

    id: number;

    datasetid: number;

    versionnumber: number;

    trainimagecount: number;

    validationimagecount: number;

    testimagecount: number;

    labelcount: number;

    notes: string;

    status: string;
}