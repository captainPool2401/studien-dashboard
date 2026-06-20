from dataclasses import dataclass
from datetime import date
from .enums import Pruefungsart


@dataclass
class Pruefungsleistung:
    """Fachklasse für eine Prüfungsleistung eines Moduls."""

    datum: date
    note: float | None
    art: Pruefungsart
    gewichtung: float = 1.0

    def __post_init__(self) -> None:
        if self.note is not None and not 1.0 <= self.note <= 5.0:
            raise ValueError("Eine Note muss zwischen 1.0 und 5.0 liegen.")
        if self.gewichtung <= 0:
            raise ValueError("Die Gewichtung einer Prüfungsleistung muss größer als 0 sein.")

    def bestanden(self) -> bool:
        """Prüft, ob die Prüfungsleistung bestanden wurde."""
        return self.note is not None and self.note <= 4.0

    def ist_bewertet(self) -> bool:
        """Gibt an, ob bereits eine Note hinterlegt ist."""
        return self.note is not None
