from abc import ABC, abstractmethod

from models.student import Student
from models.studiengang import Studiengang


class DashboardRepository(ABC):
    """Abstrakte Schnittstelle für den Datenzugriff des Dashboards."""

    @abstractmethod
    def load(self) -> tuple[Student, Studiengang] | None:
        """Lädt Student und Studiengang aus einer Datenquelle."""

    @abstractmethod
    def save(self, student: Student, studiengang: Studiengang) -> None:
        """Speichert Student und Studiengang in einer Datenquelle."""
