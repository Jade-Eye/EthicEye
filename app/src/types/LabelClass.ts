/*
=========================================================
Label Class

Represents a YOLO class.

Examples
--------
Snatching
Theft
Harassment
=========================================================
*/

export interface LabelClass {

    id: number;

    categoryid: number;

    name: string;

    description: string;

    labeltype: string;

    status: string;

    /*
    -----------------------------------------------------
    Annotation Color

    Example:
    #FF0000
    #3498DB
    #9B59B6
    -----------------------------------------------------
    */
    color: string;
}