from dataclasses import dataclass
from datetime import date


@dataclass
class Lerneinheit:
    """Fachklasse für eine dokumentierte Lerneinheit."""

    datum: date
    dauer_stunden: float
    beschreibung: str = ""

    def __post_init__(self) -> None:
        if self.dauer_stunden < 0:
            raise ValueError("Lernstunden dürfen nicht negativ sein.")
