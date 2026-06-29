"""
Dashboard Statistics Schema
"""

from pydantic import BaseModel


class DashboardStatisticsResponse(
    BaseModel
):

    categories: int

    datasets: int

    datasetversions: int

    videos: int

    frames: int

    annotations: int

    trainingjobs: int