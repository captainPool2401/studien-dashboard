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
        # Der Controller hält die Objekte, die er zur Koordination braucht.
        # Er berechnet selbst keine Kennzahlen, sondern delegiert an den Service.
        self.student = student
        self.studiengang = studiengang
        self.statistics_service = statistics_service
        self.repository = repository

    def lade_dashboard_daten(self, semester_nummer: int | None = None) -> DashboardDataDTO:
        """Liefert vorbereitete Dashboard-Daten für die View."""
        # Die View fragt beim Controller nach Daten.
        # Der Controller lässt den Service daraus ein DTO für die Anzeige bauen.
        return self.statistics_service.erstelle_dashboard_daten(
            student=self.student,
            studiengang=self.studiengang,
            semester_nummer=semester_nummer,
        )

    def speichere_daten(self) -> None:
        """Speichert den aktuellen Stand über das Repository."""
        # Die View speichert nicht direkt in JSON. Sie sagt nur dem Controller,
        # dass gespeichert werden soll. Das Repository übernimmt den Dateizugriff.
        self.repository.save(self.student, self.studiengang)
