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
        # Der Projektpfad wird ausgehend von dieser Datei bestimmt.
        # Dadurch funktioniert das Laden der JSON-Datei auch dann, wenn das
        # Programm aus einem anderen Arbeitsverzeichnis gestartet wird.
        project_root = Path(__file__).resolve().parent
        data_file = project_root / "data" / "study_data.json"

        # Das Repository ist für den Datenzugriff zuständig.
        # Die restliche Anwendung muss dadurch nicht wissen, wie JSON intern
        # gelesen oder geschrieben wird.
        self.repository = JsonDashboardRepository(data_file)
        dashboard_data = self.repository.load()
        if dashboard_data is None:
            # Falls noch keine JSON-Datei vorhanden ist, werden Beispieldaten
            # erzeugt. So kann der Prototyp sofort gestartet werden.
            dashboard_data = create_sample_project()

        student, studiengang = dashboard_data
        # Der Service enthält fachliche Berechnungen, z. B. Fortschritt,
        # Durchschnitt und Lernstunden.
        self.statistics_service = StatisticsService()
        # Der Controller vermittelt zwischen View, Service und Repository.
        # Die GUI ruft später nur noch Methoden des Controllers auf.
        self.controller = DashboardController(
            student=student,
            studiengang=studiengang,
            statistics_service=self.statistics_service,
            repository=self.repository,
        )
        # Die View ist die sichtbare Tkinter-Oberfläche.
        self.view = DashboardView(self.controller)

    def run(self) -> None:
        """Startet die grafische Oberfläche."""
        self.view.run()
