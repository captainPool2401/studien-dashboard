from dataclasses import dataclass, field
from datetime import date
from .modul import Modul


@dataclass
class Semester:
    """Fachklasse für ein Studiensemester."""

    nummer: int
    startdatum: date
    enddatum: date
    module: list[Modul] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.enddatum < self.startdatum:
            raise ValueError("Das Semesterende darf nicht vor dem Semesterstart liegen.")

    def add_modul(self, modul: Modul) -> None:
        """Fügt dem Semester ein Modul hinzu."""
        self.module.append(modul)
