from dataclasses import dataclass, field
from datetime import date
from .enums import Belegungsstatus
from .modul import Modul
from .lerneinheit import Lerneinheit


@dataclass
class Belegung:
    """Verbindet einen Studenten mit einem belegten Modul."""

    # Eine Belegung zeigt auf ein Modul und speichert individuelle Daten
    # des Studenten zu genau diesem Modul.
    modul: Modul
    belegungsdatum: date
    # Der Status ist ein Enum. Dadurch sind nur feste Werte erlaubt.
    status: Belegungsstatus = Belegungsstatus.OFFEN
    lerneinheiten: list[Lerneinheit] = field(default_factory=list)

    def add_lerneinheit(self, lerneinheit: Lerneinheit) -> None:
        """Fügt eine Lerneinheit zur Belegung hinzu."""
        self.lerneinheiten.append(lerneinheit)

    def lernstunden_gesamt(self) -> float:
        """Berechnet die erfassten Lernstunden für diese Belegung."""
        # Alle einzelnen Lerneinheiten werden addiert.
        return sum(einheit.dauer_stunden for einheit in self.lerneinheiten)

    def lernstunden_pro_ects(self) -> float:
        """Berechnet den Lernaufwand pro ECTS-Punkt."""
        if self.modul.ects == 0:
            return 0.0
        return self.lernstunden_gesamt() / self.modul.ects

    def ist_bestanden(self) -> bool:
        return self.status == Belegungsstatus.BESTANDEN

    @property
    def note(self) -> float | None:
        """Liefert die Note des zugehörigen Moduls.

        Die Note wird fachlich bei der Prüfungsleistung geführt. Diese Property
        erleichtert Auswertungen auf Belegungsebene, ohne die Note doppelt zu speichern.
        """
        # Kapselung: Von außen kann belegung.note gelesen werden, aber intern
        # kommt der Wert aus dem Modul bzw. der Prüfungsleistung.
        return self.modul.note()
