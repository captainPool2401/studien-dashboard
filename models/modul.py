from dataclasses import dataclass, field
from .pruefungsleistung import Pruefungsleistung


@dataclass
class Modul:
    """Fachklasse für ein Studienmodul mit ECTS und Prüfungsleistungen."""

    name: str
    ects: int
    # Ein Modul kann mehrere Prüfungsleistungen besitzen.
    # In diesem Prototyp ist es meistens eine Prüfung, aber die Liste macht
    # spätere Erweiterungen möglich.
    pruefungsleistungen: list[Pruefungsleistung] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.ects < 0:
            raise ValueError("ECTS dürfen nicht negativ sein.")

    def add_pruefungsleistung(self, pruefung: Pruefungsleistung) -> None:
        """Ordnet dem Modul eine Prüfungsleistung zu."""
        self.pruefungsleistungen.append(pruefung)

    def note(self) -> float | None:
        """Berechnet die gewichtete Modulnote aus bewerteten Prüfungsleistungen."""
        # Nicht bewertete Prüfungsleistungen werden ignoriert.
        bewertete_pruefungen = [p for p in self.pruefungsleistungen if p.ist_bewertet()]
        gewichtung_summe = sum(p.gewichtung for p in bewertete_pruefungen)
        if gewichtung_summe == 0:
            return None
        # Gewichtete Note = Summe(Note * Gewichtung) / Summe(Gewichtung).
        return sum(p.note * p.gewichtung for p in bewertete_pruefungen if p.note is not None) / gewichtung_summe

    def ist_bestanden(self) -> bool:
        """Prüft, ob mindestens eine Prüfungsleistung bestanden wurde."""
        return any(pruefung.bestanden() for pruefung in self.pruefungsleistungen)
