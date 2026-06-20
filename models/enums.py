from enum import Enum


class Belegungsstatus(Enum):
    """Status einer individuellen Modulbelegung."""

    OFFEN = "offen"
    IN_BEARBEITUNG = "in_bearbeitung"
    BESTANDEN = "bestanden"
    NICHT_BESTANDEN = "nicht_bestanden"


class Pruefungsart(Enum):
    """Zulässige Arten von Prüfungsleistungen."""

    KLAUSUR = "Klausur"
    HAUSARBEIT = "Hausarbeit"
    PROJEKTARBEIT = "Projektarbeit"
