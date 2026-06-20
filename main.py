from application import Application


def main() -> None:
    """Startet das Studien-Dashboard.

    Diese Datei ist der Einstiegspunkt des Programms. Wenn in der
    Installationsanleitung `python main.py` ausgeführt wird, landet Python hier.
    """
    # Die Application-Klasse baut die eigentliche Anwendung zusammen.
    app = Application()
    # Danach wird die grafische Oberfläche gestartet.
    app.run()


if __name__ == "__main__":
    main()
