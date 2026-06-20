from datetime import date

from models.student import Student
from models.studiengang import Studiengang
from models.semester import Semester
from models.modul import Modul
from models.belegung import Belegung
from models.lerneinheit import Lerneinheit
from models.pruefungsleistung import Pruefungsleistung
from models.enums import Belegungsstatus, Pruefungsart
from models.ziel import Ziel


def create_sample_project() -> tuple[Student, Studiengang]:
    """Erzeugt plausible Beispieldaten für den Dashboard-Prototyp."""
    # Zuerst wird die allgemeine Studienstruktur aufgebaut.
    studiengang = Studiengang("B.Sc. Cyber Security", 180, 6)

    # Ein Studiengang besteht aus Semestern.
    semester_1 = Semester(1, date(2025, 10, 1), date(2026, 3, 31))
    semester_2 = Semester(2, date(2026, 4, 1), date(2026, 9, 30))

    # Jedes Semester enthält Module. Die Note wird später an der
    # Prüfungsleistung gespeichert.
    oop = Modul("Objektorientierte Programmierung", 5)
    oop.add_pruefungsleistung(Pruefungsleistung(date(2026, 5, 15), 1.7, Pruefungsart.PROJEKTARBEIT))

    db = Modul("Datenbanken", 5)
    db.add_pruefungsleistung(Pruefungsleistung(date(2026, 6, 20), None, Pruefungsart.KLAUSUR))

    sec = Modul("IT-Sicherheit", 5)
    sec.add_pruefungsleistung(Pruefungsleistung(date(2026, 7, 10), 2.0, Pruefungsart.HAUSARBEIT))

    semester_1.add_modul(oop)
    semester_1.add_modul(db)
    semester_2.add_modul(sec)

    studiengang.add_semester(semester_1)
    studiengang.add_semester(semester_2)

    # Danach werden die individuellen Studentendaten ergänzt.
    student = Student("IU14109769", "Mohammed Ali Mackfaye", date(2025, 10, 1))
    # Ziele sind eigene Domain-Objekte, weil Zielwert, aktueller Wert und
    # Status fachlich zusammengehören.
    student.add_ziel(Ziel("Studium abschließen", 180, 10, "in Bearbeitung"))
    student.add_ziel(Ziel("Angestrebter Notendurchschnitt", 2.0, 1.85, "im Zielbereich"))

    belegung_oop = Belegung(oop, date(2026, 4, 1), Belegungsstatus.BESTANDEN)
    # Lernzeiten gehören zur Belegung, weil sie pro Student und Modul
    # individuell sind.
    belegung_oop.add_lerneinheit(Lerneinheit(date(2026, 4, 5), 3.5, "UML wiederholt"))
    belegung_oop.add_lerneinheit(Lerneinheit(date(2026, 4, 7), 5.0, "Python-Klassen umgesetzt"))

    belegung_db = Belegung(db, date(2026, 4, 1), Belegungsstatus.IN_BEARBEITUNG)
    belegung_db.add_lerneinheit(Lerneinheit(date(2026, 4, 10), 2.0, "SQL Grundlagen"))

    belegung_sec = Belegung(sec, date(2026, 4, 1), Belegungsstatus.BESTANDEN)
    belegung_sec.add_lerneinheit(Lerneinheit(date(2026, 4, 12), 4.0, "CIA-Triade und Bedrohungen"))

    student.add_belegung(belegung_oop)
    student.add_belegung(belegung_db)
    student.add_belegung(belegung_sec)

    return student, studiengang
