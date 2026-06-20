from dataclasses import dataclass


@dataclass
class Ziel:
    """Fachklasse für ein persönliches Studienziel."""

    # Beispiel: "Studium abschließen" mit Zielwert 180 ECTS.
    bezeichnung: str
    zielwert: float
    aktueller_wert: float = 0.0
    status: str = "offen"

    def __post_init__(self) -> None:
        if self.zielwert < 0:
            raise ValueError("Ein Zielwert darf nicht negativ sein.")

    def aktualisiere(self, aktueller_wert: float, status: str | None = None) -> None:
        """Aktualisiert aktuellen Wert und optional den Zielstatus."""
        if aktueller_wert < 0:
            raise ValueError("Der aktuelle Zielwert darf nicht negativ sein.")
        self.aktueller_wert = aktueller_wert
        if status is not None:
            self.status = status

    def zielerreichung_prozent(self) -> float:
        """Berechnet die Zielerreichung in Prozent."""
        # Beispiel: 10 erreichte ECTS von 180 ECTS ergeben ca. 5,56 Prozent.
        if self.zielwert == 0:
            return 0.0
        return self.aktueller_wert / self.zielwert * 100
