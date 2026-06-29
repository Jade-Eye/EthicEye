/*
=========================================================
Training Job Type
=========================================================
*/

export interface TrainingJob {

    id: number;

    datasetversionid: number;

    modelname: string;

    modeltype: string;

    epochs: number;

    batchsize: number;

    imagewidth: number;

    imageheight: number;

    status: string;
}