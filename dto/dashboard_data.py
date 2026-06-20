from dataclasses import dataclass


@dataclass(frozen=True)
class ModuleDashboardDTO:
    """Anzeigeinformationen zu einem belegten Modul.

    DTO bedeutet Data Transfer Object. Diese Klasse transportiert nur Daten
    von Controller/Service zur View und enthält keine Fachlogik.
    """

    name: str
    ects: int
    status: str
    note: str
    lernstunden: str
    stunden_pro_ects: str


@dataclass(frozen=True)
class ZielDashboardDTO:
    """Anzeigeinformationen zu einem Studienziel.

    Die Werte sind bereits als Text vorbereitet, damit die GUI nichts mehr
    berechnen oder formatieren muss.
    """

    bezeichnung: str
    zielwert: str
    aktueller_wert: str
    status: str


@dataclass(frozen=True)
class DashboardDataDTO:
    """DTO für alle Daten, die die Dashboard-View anzeigen soll.

    `frozen=True` bedeutet, dass das DTO nach dem Erstellen nicht mehr
    verändert wird. Dadurch ist klar: Es dient nur als Transportobjekt.
    """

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
