from dataclasses import dataclass, field
from datetime import date
from .belegung import Belegung
from .enums import Belegungsstatus
from .ziel import Ziel


@dataclass
class Student:
    """Fachklasse für studentische Stammdaten und individuelle Belegungen."""

    # Typannotationen machen sichtbar, welche Art von Wert erwartet wird.
    matrikelnummer: str
    name: str
    startdatum: date
    # default_factory=list sorgt dafür, dass jeder Student eine eigene Liste
    # bekommt. Ohne default_factory könnten mehrere Objekte dieselbe Liste teilen.
    belegungen: list[Belegung] = field(default_factory=list)
    ziele: list[Ziel] = field(default_factory=list)

    def add_belegung(self, belegung: Belegung) -> None:
        """Fügt eine Modulbelegung hinzu."""
        # Die Liste wird nicht direkt von außen ersetzt, sondern über eine
        # Methode erweitert. Das ist eine einfache Form von Kapselung.
        self.belegungen.append(belegung)

    def add_ziel(self, ziel: Ziel) -> None:
        """Fügt ein persönliches Studienziel hinzu."""
        self.ziele.append(ziel)

    def absolvierte_ects(self) -> int:
        # Nur bestandene Belegungen zählen als absolvierte ECTS.
        return sum(b.modul.ects for b in self.belegungen if b.status == Belegungsstatus.BESTANDEN)

    def notendurchschnitt(self) -> float | None:
        # Der Notendurchschnitt wird ECTS-gewichtet berechnet:
        # Summe(Note * ECTS) / Summe(ECTS).
        bewertete = [b for b in self.belegungen if b.note is not None]
        ects_summe = sum(b.modul.ects for b in bewertete)
        if ects_summe == 0:
            return None
        return sum(b.note * b.modul.ects for b in bewertete) / ects_summe

    def lernstunden_gesamt(self) -> float:
        return sum(b.lernstunden_gesamt() for b in self.belegungen)

    def offene_belegungen(self) -> list[Belegung]:
        """Liefert alle Belegungen, die noch nicht bestanden sind."""
        return [b for b in self.belegungen if b.status != Belegungsstatus.BESTANDEN]
