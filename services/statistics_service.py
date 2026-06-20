from dto.dashboard_data import DashboardDataDTO, ModuleDashboardDTO, ZielDashboardDTO
from models.student import Student
from models.studiengang import Studiengang


class StatisticsService:
    """Service für studienbezogene Kennzahlen und Dashboard-Daten."""

    def fortschritt_prozent(self, student: Student, studiengang: Studiengang) -> float:
        """Berechnet den Studienfortschritt anhand bestandener ECTS."""
        # Studienfortschritt = bereits bestandene ECTS / gesamte ECTS.
        # Beispiel: 10 bestandene ECTS von 180 ECTS ergeben 5,56 Prozent.
        if studiengang.gesamt_ects == 0:
            return 0.0
        return student.absolvierte_ects() / studiengang.gesamt_ects * 100

    def verbleibende_ects(self, student: Student, studiengang: Studiengang) -> int:
        """Berechnet die noch offenen ECTS bis zum Studienabschluss."""
        # max(..., 0) verhindert negative Werte, falls mehr ECTS als geplant
        # eingetragen wurden.
        return max(studiengang.gesamt_ects - student.absolvierte_ects(), 0)

    def notendurchschnitt_text(self, student: Student) -> str:
        """Formatiert den gewichteten Notendurchschnitt."""
        # Die eigentliche Durchschnittsberechnung liegt in der Domain-Klasse
        # Student. Der Service formatiert das Ergebnis nur für das Dashboard.
        durchschnitt = student.notendurchschnitt()
        return "-" if durchschnitt is None else f"{durchschnitt:.2f}"

    def lernstunden_gesamt(self, student: Student) -> float:
        """Berechnet die Summe aller erfassten Lernstunden."""
        return student.lernstunden_gesamt()

    def erstelle_dashboard_daten(
        self,
        student: Student,
        studiengang: Studiengang,
        semester_nummer: int | None = None,
    ) -> DashboardDataDTO:
        """Bereitet alle für die View benötigten Dashboard-Daten auf."""
        # Standardmäßig werden alle Belegungen angezeigt.
        belegungen = student.belegungen
        if semester_nummer is not None:
            # Wenn ein Semester ausgewählt wurde, werden nur die Module dieses
            # Semesters angezeigt.
            semester = next((s for s in studiengang.semester if s.nummer == semester_nummer), None)
            erlaubte_module = {modul.name for modul in semester.module} if semester else set()
            belegungen = [b for b in belegungen if b.modul.name in erlaubte_module]

        # Aus Domain-Objekten werden einfache Anzeigeobjekte gebaut.
        # Dadurch muss die View nicht direkt mit Student, Modul oder Belegung
        # rechnen.
        module = [
            ModuleDashboardDTO(
                name=belegung.modul.name,
                ects=belegung.modul.ects,
                status=belegung.status.value,
                note="-" if belegung.note is None else f"{belegung.note:.1f}",
                lernstunden=f"{belegung.lernstunden_gesamt():.1f}",
                stunden_pro_ects=f"{belegung.lernstunden_pro_ects():.1f}",
            )
            for belegung in belegungen
        ]

        # Auch Studienziele werden als fertige Anzeigedaten übergeben.
        ziele = [
            ZielDashboardDTO(
                bezeichnung=ziel.bezeichnung,
                zielwert=f"{ziel.zielwert:.2f}",
                aktueller_wert=f"{ziel.aktueller_wert:.2f}",
                status=ziel.status,
            )
            for ziel in student.ziele
        ]

        # Hier werden die Gesamtkennzahlen für die vier Karten im Dashboard
        # vorbereitet.
        absolvierte_ects = student.absolvierte_ects()
        gesamt_ects = studiengang.gesamt_ects
        return DashboardDataDTO(
            student_name=student.name,
            studiengang_name=studiengang.name,
            fortschritt=f"{self.fortschritt_prozent(student, studiengang):.1f} %",
            ects=f"{absolvierte_ects} / {gesamt_ects}",
            notendurchschnitt=self.notendurchschnitt_text(student),
            lernstunden=f"{self.lernstunden_gesamt(student):.1f} h",
            verbleibende_ects=self.verbleibende_ects(student, studiengang),
            semester_nummern=[semester.nummer for semester in studiengang.semester],
            module=module,
            ziele=ziele,
        )
