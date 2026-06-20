# Phase 2 Notizen

## Untersuchte OOP-Konzepte

- Klassen: Student, Studiengang, Semester, Modul, Pruefungsleistung, Belegung, Lerneinheit
- Enums: Belegungsstatus, Pruefungsart
- Komposition: Studiengang enthält Semester, Semester enthält Module, Belegung enthält Lerneinheiten
- Assoziation: Student besitzt Belegungen; Belegung verweist auf Modul
- Kapselung: Berechnungen erfolgen über Methoden wie `notendurchschnitt()` oder `lernstunden_gesamt()`

## Technische Erweiterungen gegenüber Phase 1

- GUI-Klasse `DashboardApp`
- Service-Klasse `StatisticsService`
- Speicherklasse `JsonStorage`
- Beispieldaten über `sample_data.py`
