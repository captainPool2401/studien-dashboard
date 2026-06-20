from enum import Enum


class Belegungsstatus(Enum):
    """Status einer individuellen Modulbelegung."""

    # Enums verhindern freie Texte wie "fertig", "done" oder Tippfehler.
    # Dadurch arbeitet der Code nur mit fest definierten Statuswerten.
    OFFEN = "offen"
    IN_BEARBEITUNG = "in_bearbeitung"
    BESTANDEN = "bestanden"
    NICHT_BESTANDEN = "nicht_bestanden"


class Pruefungsart(Enum):
    """Zulässige Arten von Prüfungsleistungen."""

    # Auch Prüfungsarten sind feste Werte. Vererbung wäre hier übertrieben,
    # weil die Prüfungsarten aktuell keine eigenen Methoden brauchen.
    KLAUSUR = "Klausur"
    HAUSARBEIT = "Hausarbeit"
    PROJEKTARBEIT = "Projektarbeit"
