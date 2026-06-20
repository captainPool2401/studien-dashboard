from dataclasses import dataclass


@dataclass(frozen=True)
class ModuleDashboardDTO:
    """Anzeigeinformationen zu einem belegten Modul."""

    name: str
    ects: int
    status: str
    note: str
    lernstunden: str
    stunden_pro_ects: str


@dataclass(frozen=True)
class ZielDashboardDTO:
    """Anzeigeinformationen zu einem Studienziel."""

    bezeichnung: str
    zielwert: str
    aktueller_wert: str
    status: str


@dataclass(frozen=True)
class DashboardDataDTO:
    """DTO für alle Daten, die die Dashboard-View anzeigen soll."""

    student_name: str
    studiengang_name: str
    fortschritt: str
    ects: str
    notendurchschnitt: str
    lernstunden: str
    verbleibende_ects: int
    semester_nummern: list[int]
    module: list[ModuleDashboardDTO]
    ziele: list[ZielDashboardDTO]
