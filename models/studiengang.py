from dataclasses import dataclass, field
from .modul import Modul
from .semester import Semester


@dataclass
class Studiengang:
    """Fachklasse für die allgemeine Studienstruktur."""

    name: str
    gesamt_ects: int
    regelstudienzeit_semester: int
    semester: list[Semester] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.gesamt_ects < 0:
            raise ValueError("Gesamt-ECTS dürfen nicht negativ sein.")
        if self.regelstudienzeit_semester < 0:
            raise ValueError("Die Regelstudienzeit darf nicht negativ sein.")

    def add_semester(self, semester: Semester) -> None:
        """Fügt dem Studiengang ein Semester hinzu."""
        self.semester.append(semester)

    def alle_module(self) -> list[Modul]:
        """Liefert alle Module über alle Semester hinweg."""
        return [modul for sem in self.semester for modul in sem.module]
