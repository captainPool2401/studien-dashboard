# Installationsanleitung - Studien-Dashboard

## Projektname

Studien-Dashboard

## Voraussetzungen

- Aktuelles Windows-System
- Python 3.11 oder neuer
- Git optional, falls das Projekt über GitHub heruntergeladen wird

## Download

Das Projekt kann über GitHub heruntergeladen werden:

https://github.com/captainPool2401/studien-dashboard

Alternativ kann das Projektverzeichnis aus der abgegebenen ZIP-Datei entpackt werden.

## Installation

1. Projektordner öffnen:

```bash
cd studien_dashboard
```

2. Virtuelle Umgebung erstellen:

```bash
python -m venv .venv
```

3. Virtuelle Umgebung aktivieren:

```bash
.venv\Scripts\activate
```

4. Abhängigkeiten installieren:

```bash
python -m pip install -r requirements.txt
```

Es werden keine externen Pakete benötigt. Die Datei `requirements.txt` ist trotzdem enthalten, damit die Installation einheitlich ausgeführt werden kann.

## Start des Programms

Das Programm wird über folgende Datei gestartet:

```bash
python main.py
```

Nach dem Start öffnet sich die Tkinter-Oberfläche des Studien-Dashboards.

## Hinweise bei Startproblemen

- Prüfen, ob Python korrekt installiert ist: `python --version`
- Prüfen, ob der Befehl im Projektordner ausgeführt wird.
- Falls `python` nicht erkannt wird, Python erneut installieren und die Option "Add Python to PATH" aktivieren.
- Falls sich kein Fenster öffnet, prüfen, ob Tkinter in der Python-Installation enthalten ist.
