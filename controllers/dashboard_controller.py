from dto.dashboard_data import DashboardDataDTO
from models.student import Student
from models.studiengang import Studiengang
from repositories.dashboard_repository import DashboardRepository
from services.statistics_service import StatisticsService


class DashboardController:
    """Vermittelt zwischen View, Service und Repository."""

    def __init__(
        self,
        student: Student,
        studiengang: Studiengang,
        statistics_service: StatisticsService,
        repository: DashboardRepository,
    ) -> None:
        self.student = student
        self.studiengang = studiengang
        self.statistics_service = statistics_service
        self.repository = repository

    def lade_dashboard_daten(self, semester_nummer: int | None = None) -> DashboardDataDTO:
        """Liefert vorbereitete Dashboard-Daten für die View."""
        return self.statistics_service.erstelle_dashboard_daten(
            student=self.student,
            studiengang=self.studiengang,
            semester_nummer=semester_nummer,
        )

    def speichere_daten(self) -> None:
        """Speichert den aktuellen Stand über das Repository."""
        self.repository.save(self.student, self.studiengang)
