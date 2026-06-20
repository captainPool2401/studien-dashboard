import json
from datetime import date
from pathlib import Path
from typing import Any

from models.belegung import Belegung
from models.enums import Belegungsstatus, Pruefungsart
from models.lerneinheit import Lerneinheit
from models.modul import Modul
from models.pruefungsleistung import Pruefungsleistung
from models.semester import Semester
from models.student import Student
from models.studiengang import Studiengang
from models.ziel import Ziel
from repositories.dashboard_repository import DashboardRepository


class JsonDashboardRepository(DashboardRepository):
    """Konkretes Repository für die Speicherung der Dashboard-Daten als JSON."""

    def __init__(self, file_path: str | Path) -> None:
        self.file_path = Path(file_path)

    def load(self) -> tuple[Student, Studiengang] | None:
        """Lädt Dashboard-Daten aus JSON oder liefert None bei fehlender Datei."""
        if not self.file_path.exists():
            return None

        with self.file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        studiengang = self._load_studiengang(data.get("studiengang", {}))
        student = self._load_student(data.get("student", {}), studiengang)
        return student, studiengang

    def save(self, student: Student, studiengang: Studiengang) -> None:
        """Speichert Dashboard-Daten als gut lesbare JSON-Datei."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(self._to_dict(student, studiengang), file, indent=2, ensure_ascii=False)

    def _load_studiengang(self, data: dict[str, Any]) -> Studiengang:
        studiengang = Studiengang(
            name=data.get("name", "Unbekannter Studiengang"),
            gesamt_ects=int(data.get("gesamt_ects", 0)),
            regelstudienzeit_semester=int(data.get("regelstudienzeit_semester", 0)),
        )

        for semester_data in data.get("semester", []):
            semester = Semester(
                nummer=int(semester_data["nummer"]),
                startdatum=date.fromisoformat(semester_data["startdatum"]),
                enddatum=date.fromisoformat(semester_data["enddatum"]),
            )
            for modul_data in semester_data.get("module", []):
                modul = Modul(name=modul_data["name"], ects=int(modul_data["ects"]))
                for pruefung_data in modul_data.get("pruefungsleistungen", []):
                    modul.add_pruefungsleistung(
                        Pruefungsleistung(
                            datum=date.fromisoformat(pruefung_data["datum"]),
                            note=pruefung_data.get("note"),
                            art=self._parse_pruefungsart(pruefung_data.get("art")),
                            gewichtung=float(pruefung_data.get("gewichtung", 1.0)),
                        )
                    )
                semester.add_modul(modul)
            studiengang.add_semester(semester)

        return studiengang

    def _load_student(self, data: dict[str, Any], studiengang: Studiengang) -> Student:
        student = Student(
            matrikelnummer=data.get("matrikelnummer", ""),
            name=data.get("name", "Unbekannter Student"),
            startdatum=date.fromisoformat(data.get("startdatum", date.today().isoformat())),
        )
        module_by_name = {modul.name: modul for modul in studiengang.alle_module()}

        for belegung_data in data.get("belegungen", []):
            modul_name = belegung_data["modul"]
            modul = module_by_name.get(modul_name, Modul(name=modul_name, ects=0))
            belegung = Belegung(
                modul=modul,
                belegungsdatum=date.fromisoformat(belegung_data["belegungsdatum"]),
                status=self._parse_belegungsstatus(belegung_data.get("status")),
            )
            for lerneinheit_data in belegung_data.get("lerneinheiten", []):
                belegung.add_lerneinheit(
                    Lerneinheit(
                        datum=date.fromisoformat(lerneinheit_data["datum"]),
                        dauer_stunden=float(lerneinheit_data["dauer_stunden"]),
                        beschreibung=lerneinheit_data.get("beschreibung", ""),
                    )
                )

            # Migration alter JSON-Stände: Früher lag die Note in der Belegung.
            alte_note = belegung_data.get("note")
            if alte_note is not None and modul.note() is None:
                modul.add_pruefungsleistung(
                    Pruefungsleistung(belegung.belegungsdatum, float(alte_note), Pruefungsart.KLAUSUR)
                )

            student.add_belegung(belegung)

        for ziel_data in data.get("ziele", []):
            student.add_ziel(
                Ziel(
                    bezeichnung=ziel_data["bezeichnung"],
                    zielwert=float(ziel_data["zielwert"]),
                    aktueller_wert=float(ziel_data.get("aktueller_wert", 0.0)),
                    status=ziel_data.get("status", "offen"),
                )
            )

        return student

    def _to_dict(self, student: Student, studiengang: Studiengang) -> dict[str, Any]:
        return {
            "student": {
                "matrikelnummer": student.matrikelnummer,
                "name": student.name,
                "startdatum": student.startdatum.isoformat(),
                "ziele": [
                    {
                        "bezeichnung": ziel.bezeichnung,
                        "zielwert": ziel.zielwert,
                        "aktueller_wert": ziel.aktueller_wert,
                        "status": ziel.status,
                    }
                    for ziel in student.ziele
                ],
                "belegungen": [
                    {
                        "modul": belegung.modul.name,
                        "belegungsdatum": belegung.belegungsdatum.isoformat(),
                        "status": belegung.status.value,
                        "lerneinheiten": [
                            {
                                "datum": lerneinheit.datum.isoformat(),
                                "dauer_stunden": lerneinheit.dauer_stunden,
                                "beschreibung": lerneinheit.beschreibung,
                            }
                            for lerneinheit in belegung.lerneinheiten
                        ],
                    }
                    for belegung in student.belegungen
                ],
            },
            "studiengang": {
                "name": studiengang.name,
                "gesamt_ects": studiengang.gesamt_ects,
                "regelstudienzeit_semester": studiengang.regelstudienzeit_semester,
                "semester": [
                    {
                        "nummer": semester.nummer,
                        "startdatum": semester.startdatum.isoformat(),
                        "enddatum": semester.enddatum.isoformat(),
                        "module": [
                            {
                                "name": modul.name,
                                "ects": modul.ects,
                                "pruefungsleistungen": [
                                    {
                                        "datum": pruefung.datum.isoformat(),
                                        "note": pruefung.note,
                                        "art": pruefung.art.value,
                                        "gewichtung": pruefung.gewichtung,
                                    }
                                    for pruefung in modul.pruefungsleistungen
                                ],
                            }
                            for modul in semester.module
                        ],
                    }
                    for semester in studiengang.semester
                ],
            },
        }

    def _parse_belegungsstatus(self, value: str | None) -> Belegungsstatus:
        try:
            return Belegungsstatus(value)
        except ValueError:
            return Belegungsstatus.OFFEN

    def _parse_pruefungsart(self, value: str | None) -> Pruefungsart:
        try:
            return Pruefungsart(value)
        except ValueError:
            return Pruefungsart.KLAUSUR
