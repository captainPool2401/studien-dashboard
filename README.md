# Studien-Dashboard

Prototypisches Studien-Dashboard für den Kurs **DLBDSOOFPP01_D - Objektorientierte und funktionale Programmierung mit Python**.

Das Projekt zeigt, wie ein in Phase 1 und Phase 2 entworfenes objektorientiertes Modell in Python umgesetzt werden kann. Im Mittelpunkt stehen Studienfortschritt, ECTS, Notendurchschnitt, Lernaufwand, Modulstatus und Zielerreichung.

## Funktionen

- Studienfortschritt über ECTS
- erreichte und verbleibende ECTS
- gewichteter Notendurchschnitt auf Basis der Prüfungsleistungen
- Lernstunden gesamt und pro Modul
- Semesterfilter für belegte Module
- Anzeige von Modulstatus und Noten
- Anzeige persönlicher Studienziele
- Speicherung und Laden der Daten als JSON
- einfache grafische Oberfläche mit Tkinter

## Projektstruktur

```text
studien_dashboard/
├── application.py
├── main.py
├── controllers/
│   └── dashboard_controller.py
├── dto/
│   └── dashboard_data.py
├── repositories/
│   ├── dashboard_repository.py
│   └── json_dashboard_repository.py
├── models/
│   ├── belegung.py
│   ├── enums.py
│   ├── lerneinheit.py
│   ├── modul.py
│   ├── pruefungsleistung.py
│   ├── semester.py
│   ├── student.py
│   ├── studiengang.py
│   └── ziel.py
├── services/
│   ├── sample_data.py
│   └── statistics_service.py
├── gui/
│   └── dashboard_app.py
├── data/
│   └── study_data.json
├── tests/
├── docs/
└── requirements.txt
```

## Architektur

Das Projekt folgt der in Phase 2 beschriebenen Schichtenlogik:

- `Application`: erzeugt Repository, Service, Controller und View.
- `View`: stellt die Tkinter-Oberfläche dar und enthält keine fachlichen Berechnungen.
- `Controller`: vermittelt zwischen View, Service und Repository.
- `Service`: berechnet Dashboard-Kennzahlen und erstellt DTOs.
- `Repository`: kapselt den Datenzugriff. Aktuell wird JSON verwendet.
- `DTO`: transportiert vorbereitete Anzeigedaten zur View.
- `Domain`: enthält fachliche Klassen wie `Student`, `Modul`, `Belegung`, `Pruefungsleistung`, `Lerneinheit` und `Ziel`.

Eine ausführlichere Erklärung der Klassen, Berechnungen und OOP-Konzepte befindet sich in `docs/code_erklaerung_phase3.md`.

## Voraussetzungen

- Python 3.11 oder neuer
- Tkinter, json, dataclasses, enum und unittest aus der Python-Standardbibliothek
- Keine externen Python-Pakete erforderlich

## Installation

### Windows

```bash
cd studien_dashboard
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

### macOS / Linux

```bash
cd studien_dashboard
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 main.py
```

## Tests

Die wichtigsten Berechnungen können mit der Standardbibliothek `unittest` geprüft werden:

```bash
python -m unittest
```

Auf macOS kann je nach Installation `python3 -m unittest` erforderlich sein.

## Datenspeicherung

Die Beispieldaten liegen in `data/study_data.json`. Das Repository `JsonDashboardRepository` lädt und speichert diese Datei. Dadurch bleibt der Datenzugriff gekapselt und könnte später durch eine andere Speicherstrategie ersetzt werden.

## Verwendete Technologien

- Python
- Tkinter für die GUI
- JSON für persistente Beispieldaten
- `dataclasses` für Domain- und DTO-Klassen
- `Enum` für feste Wertebereiche
- `unittest` für einfache Tests

## Startdatei

Das Programm wird über `main.py` gestartet:

```bash
python main.py
```
