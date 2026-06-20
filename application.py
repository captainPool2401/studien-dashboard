from pathlib import Path

from controllers.dashboard_controller import DashboardController
from gui.dashboard_app import DashboardView
from repositories.json_dashboard_repository import JsonDashboardRepository
from services.sample_data import create_sample_project
from services.statistics_service import StatisticsService


class Application:
    """Composition Root der Anwendung.

    Die Klasse erzeugt Repository, Service, Controller und View und verbindet
    diese Komponenten miteinander. Fachlogik oder GUI-Details liegen hier nicht.
    """

    def __init__(self) -> None:
        project_root = Path(__file__).resolve().parent
        data_file = project_root / "data" / "study_data.json"

        self.repository = JsonDashboardRepository(data_file)
        dashboard_data = self.repository.load()
        if dashboard_data is None:
            dashboard_data = create_sample_project()

        student, studiengang = dashboard_data
        self.statistics_service = StatisticsService()
        self.controller = DashboardController(
            student=student,
            studiengang=studiengang,
            statistics_service=self.statistics_service,
            repository=self.repository,
        )
        self.view = DashboardView(self.controller)

    def run(self) -> None:
        """Startet die grafische Oberfläche."""
        self.view.run()
