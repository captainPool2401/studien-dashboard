import unittest

from services.sample_data import create_sample_project
from services.statistics_service import StatisticsService


class StatisticsServiceTest(unittest.TestCase):
    """Tests für zentrale Kennzahlen des Studien-Dashboards."""

    def setUp(self) -> None:
        self.student, self.studiengang = create_sample_project()
        self.service = StatisticsService()

    def test_absolvierte_ects_werden_aus_bestandenen_belegungen_berechnet(self) -> None:
        self.assertEqual(self.student.absolvierte_ects(), 10)

    def test_notendurchschnitt_wird_ects_gewichtet_berechnet(self) -> None:
        self.assertEqual(self.student.notendurchschnitt(), 1.85)

    def test_dashboard_dto_enthaelt_anzeigedaten(self) -> None:
        daten = self.service.erstelle_dashboard_daten(self.student, self.studiengang)

        self.assertEqual(daten.ects, "10 / 180")
        self.assertEqual(daten.notendurchschnitt, "1.85")
        self.assertEqual(len(daten.module), 3)
        self.assertEqual(len(daten.ziele), 2)


if __name__ == "__main__":
    unittest.main()
