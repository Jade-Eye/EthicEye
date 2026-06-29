"""
Dashboard Service
"""

from repositories.dashboard_repository import (
    DashboardRepository
)


class DashboardService:

    def __init__(self):

        self.repository = (
            DashboardRepository()
        )

    def get_statistics(
        self,
        db
    ):

        return (
            self.repository
            .get_statistics(
                db
            )
        )