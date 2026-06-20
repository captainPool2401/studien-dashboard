from dataclasses import dataclass
from datetime import date
from .enums import Pruefungsart


@dataclass
class Pruefungsleistung:
    """Fachklasse für eine Prüfungsleistung eines Moduls."""

    datum: date
    # None bedeutet: Die Prüfung ist noch nicht bewertet.
    note: float | None
    # Die Prüfungsart ist ein Enum statt einer Vererbungshierarchie.
    # Das reicht, weil Klausur, Hausarbeit und Projektarbeit aktuell kein
    # unterschiedliches Verhalten benötigen.
    art: Pruefungsart
    gewichtung: float = 1.0

    def __post_init__(self) -> None:
        # __post_init__ wird bei Dataclasses nach dem Erzeugen des Objekts
        # automatisch ausgeführt. Hier werden einfache Fachregeln geprüft.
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
