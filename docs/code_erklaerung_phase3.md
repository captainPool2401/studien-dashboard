# Code-Erklärung für Phase 3

## Welche Datei startet das Programm?

Das Programm wird über `main.py` gestartet. Dort wird eine `Application` erzeugt und anschließend mit `app.run()` gestartet.

```text
main.py -> Application -> DashboardView
```

Die Datei `application.py` baut die Anwendung zusammen. Dort werden Repository, Service, Controller und View erzeugt und miteinander verbunden.

## Welche Klassen gibt es und wofür sind sie da?

### Start und Architektur

- `Application`: Startet die Anwendung und verbindet alle Schichten.
- `DashboardController`: Vermittelt zwischen GUI, Service und Repository.
- `DashboardView`: Zeigt die Tkinter-Oberfläche an.
- `StatisticsService`: Berechnet Kennzahlen für das Dashboard.
- `DashboardRepository`: Abstrakte Schnittstelle für Datenzugriff.
- `JsonDashboardRepository`: Konkrete JSON-Implementierung des Repository.
- `DashboardDataDTO`, `ModuleDashboardDTO`, `ZielDashboardDTO`: Transportieren vorbereitete Daten zur View.

### Domain-Klassen

- `Student`: Enthält Stammdaten, Belegungen, Ziele und berechnet ECTS/Durchschnitt.
- `Studiengang`: Enthält die allgemeine Studienstruktur.
- `Semester`: Enthält Module eines Semesters.
- `Modul`: Enthält ECTS und Prüfungsleistungen.
- `Belegung`: Verbindet Student und Modul und enthält Status sowie Lernzeiten.
- `Pruefungsleistung`: Enthält Prüfungsdatum, Note, Prüfungsart und Gewichtung.
- `Lerneinheit`: Enthält Datum, Dauer und Beschreibung einer Lernzeit.
- `Ziel`: Enthält persönliche Studienziele.
- `Belegungsstatus`: Enum für Statuswerte einer Belegung.
- `Pruefungsart`: Enum für Klausur, Hausarbeit und Projektarbeit.

## Wo wird der Studienfortschritt berechnet?

Der Studienfortschritt wird in `services/statistics_service.py` in der Methode `fortschritt_prozent()` berechnet.

Die Formel lautet:

```text
bestandene ECTS / gesamte ECTS * 100
```

Die bestandenen ECTS kommen aus `models/student.py` über die Methode `absolvierte_ects()`.

## Wo wird der Notendurchschnitt berechnet?

Der gewichtete Notendurchschnitt wird in `models/student.py` in der Methode `notendurchschnitt()` berechnet.

Die Formel lautet:

```text
Summe(Note * ECTS) / Summe(ECTS)
```

Die Note selbst liegt fachlich bei `Pruefungsleistung`. Die `Belegung` speichert die Note nicht doppelt, sondern liest sie über das zugehörige Modul.

## Wo werden JSON-Daten geladen und gespeichert?

JSON-Daten werden in `repositories/json_dashboard_repository.py` geladen und gespeichert.

- `load()`: liest `data/study_data.json` und baut daraus Domain-Objekte.
- `save()`: wandelt Domain-Objekte in Dictionaries um und speichert sie als JSON.
- `_to_dict()`: bereitet Objekte für `json.dump()` vor.

Die GUI greift nicht direkt auf JSON zu. Sie löst das Speichern über den Controller aus.

## Warum gibt es Service, Repository, Controller und View?

Diese Aufteilung trennt Verantwortlichkeiten:

- `View`: Anzeige der Oberfläche, keine Fachberechnung.
- `Controller`: Koordination zwischen View, Service und Repository.
- `Service`: Fachliche Berechnungen und Aufbereitung der Dashboard-Daten.
- `Repository`: Laden und Speichern von Daten.
- `Domain`: Fachliche Klassen des Studien-Dashboards.
- `DTO`: Datenpaket für die Übergabe vom Service/Controller zur View.

Dadurch ist der Code leichter verständlich und einzelne Teile können später ausgetauscht werden. Zum Beispiel könnte das JSON-Repository später durch SQLite ersetzt werden, ohne die GUI umzubauen.

## Welche OOP-Konzepte werden konkret genutzt?

- Klassen: Alle fachlichen Objekte sind als Klassen modelliert.
- Objekte: Beim Start werden konkrete Objekte wie `Student`, `Modul` und `Belegung` erzeugt.
- Komposition: `Studiengang` enthält `Semester`, `Semester` enthält `Modul`, `Modul` enthält `Pruefungsleistung`.
- Assoziation: `Belegung` verbindet `Student` und `Modul`.
- Kapselung: Änderungen laufen über Methoden wie `add_belegung()` oder `add_lerneinheit()`.
- Abstraktion: `DashboardRepository` beschreibt allgemein, was ein Repository können muss.
- Polymorphie: Der Controller arbeitet mit `DashboardRepository`, nicht direkt mit `JsonDashboardRepository`.
- Enums: `Belegungsstatus` und `Pruefungsart` verhindern freie Texte und Tippfehler.
- Vererbung: Wird bewusst kaum genutzt. Für Prüfungsarten reicht ein Enum, weil die Arten kein eigenes Verhalten haben.

## Wo sieht man Kapselung?

Kapselung sieht man zum Beispiel hier:

- `Student.add_belegung()` fügt Belegungen kontrolliert hinzu.
- `Belegung.add_lerneinheit()` fügt Lernzeiten kontrolliert hinzu.
- `Belegung.note` ist eine Property. Die Note wird gelesen, aber nicht doppelt gespeichert.
- `JsonDashboardRepository` kapselt den Dateizugriff. Andere Klassen müssen nicht wissen, wie JSON gespeichert wird.

## Wo sieht man Typannotationen?

Typannotationen stehen fast überall an Attributen, Parametern und Rückgabewerten, zum Beispiel:

```text
def fortschritt_prozent(self, student: Student, studiengang: Studiengang) -> float
```

Dadurch ist erkennbar, welche Objekte eine Methode erwartet und was sie zurückgibt.

## Wo sieht man Dataclasses?

Dataclasses werden in den Domain- und DTO-Klassen genutzt, zum Beispiel:

- `Student`
- `Modul`
- `Belegung`
- `Pruefungsleistung`
- `Lerneinheit`
- `Ziel`
- `DashboardDataDTO`

Dataclasses sparen technischen Code für Konstruktoren und machen die Datenstruktur übersichtlich.

## Wo sieht man Enums?

Enums stehen in `models/enums.py`.

- `Belegungsstatus`: `OFFEN`, `IN_BEARBEITUNG`, `BESTANDEN`, `NICHT_BESTANDEN`
- `Pruefungsart`: `KLAUSUR`, `HAUSARBEIT`, `PROJEKTARBEIT`

Enums sind sinnvoll, weil dadurch nur erlaubte Werte verwendet werden.
