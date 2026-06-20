import tkinter as tk
from tkinter import ttk, messagebox

from controllers.dashboard_controller import DashboardController
from dto.dashboard_data import DashboardDataDTO


class DashboardView:
    """Tkinter-View des Studien-Dashboards."""

    def __init__(self, controller: DashboardController) -> None:
        # Die View bekommt nur den Controller. Sie kennt Repository und Service
        # nicht direkt. Dadurch bleibt die Oberfläche von der Fachlogik getrennt.
        self.controller = controller
        self.current_semester: int | None = None
        # Beim Start werden die ersten Dashboard-Daten geladen.
        self.dashboard_data = self.controller.lade_dashboard_daten()
        self.root = tk.Tk()
        self.root.title("Studien-Dashboard")
        self.root.geometry("1050x650")
        self.root.minsize(900, 550)

        self._build_layout()
        self._populate_modules()
        self._update_summary()

    def run(self) -> None:
        """Startet die Tkinter-Hauptschleife."""
        self.root.mainloop()

    def _build_layout(self) -> None:
        # In dieser Methode wird nur die Oberfläche aufgebaut:
        # Header, Kennzahlen-Karten, Semester-Navigation und Tabelle.
        self.header = ttk.Frame(self.root, padding=15)
        self.header.pack(fill="x")

        title = ttk.Label(self.header, text="Studien-Dashboard", font=("Arial", 20, "bold"))
        title.pack(anchor="w")

        subtitle = ttk.Label(
            self.header,
            text=f"{self.dashboard_data.student_name} | {self.dashboard_data.studiengang_name}",
            font=("Arial", 11),
        )
        subtitle.pack(anchor="w", pady=(4, 0))

        self.summary_frame = ttk.Frame(self.root, padding=(15, 5))
        self.summary_frame.pack(fill="x")

        self.summary_labels: dict[str, ttk.Label] = {}
        for key in ["Fortschritt", "ECTS", "Notendurchschnitt", "Lernstunden"]:
            # Jede Kennzahl bekommt eine eigene kleine Karte.
            card = ttk.LabelFrame(self.summary_frame, text=key, padding=10)
            card.pack(side="left", fill="x", expand=True, padx=5)
            label = ttk.Label(card, text="-", font=("Arial", 14, "bold"))
            label.pack(anchor="center")
            self.summary_labels[key] = label

        self.content = ttk.Frame(self.root, padding=15)
        self.content.pack(fill="both", expand=True)

        self.sidebar = ttk.LabelFrame(self.content, text="Semester", padding=10)
        self.sidebar.pack(side="left", fill="y", padx=(0, 10))

        for semester_nummer in self.dashboard_data.semester_nummern:
            # Durch lambda mit Default-Wert wird die jeweilige Semester-Nummer
            # korrekt an den Button gebunden.
            button = ttk.Button(
                self.sidebar,
                text=f"Semester {semester_nummer}",
                command=lambda nummer=semester_nummer: self._populate_modules(nummer),
            )
            button.pack(fill="x", pady=4)

        self.table_frame = ttk.LabelFrame(self.content, text="Module und Belegungen", padding=10)
        self.table_frame.pack(side="left", fill="both", expand=True)

        columns = ("modul", "ects", "status", "note", "lernstunden", "stunden_pro_ects")
        self.tree = ttk.Treeview(self.table_frame, columns=columns, show="headings")
        self.tree.heading("modul", text="Modul")
        self.tree.heading("ects", text="ECTS")
        self.tree.heading("status", text="Status")
        self.tree.heading("note", text="Note")
        self.tree.heading("lernstunden", text="Lernstunden")
        self.tree.heading("stunden_pro_ects", text="h / ECTS")

        self.tree.column("modul", width=260)
        self.tree.column("ects", width=60, anchor="center")
        self.tree.column("status", width=120, anchor="center")
        self.tree.column("note", width=70, anchor="center")
        self.tree.column("lernstunden", width=100, anchor="center")
        self.tree.column("stunden_pro_ects", width=90, anchor="center")
        self.tree.pack(fill="both", expand=True)

        self.goals_frame = ttk.LabelFrame(self.content, text="Ziele", padding=10)
        self.goals_frame.pack(side="left", fill="y", padx=(10, 0))
        self.goal_labels: list[ttk.Label] = []

        self.actions = ttk.Frame(self.root, padding=(15, 0, 15, 15))
        self.actions.pack(fill="x")

        ttk.Button(self.actions, text="Daten als JSON speichern", command=self._save_data).pack(side="left")
        ttk.Button(self.actions, text="Alle Module anzeigen", command=lambda: self._populate_modules()).pack(side="left", padx=8)

    def _populate_modules(self, semester_nummer: int | None = None) -> None:
        # Beim Klick auf ein Semester werden neue DTO-Daten vom Controller
        # geholt. Die View berechnet die Werte nicht selbst.
        self.current_semester = semester_nummer
        self.dashboard_data = self.controller.lade_dashboard_daten(semester_nummer)
        for item in self.tree.get_children():
            self.tree.delete(item)

        for modul in self.dashboard_data.module:
            # Das DTO enthält bereits formatierte Werte wie Note und Lernstunden.
            self.tree.insert(
                "",
                "end",
                values=(
                    modul.name,
                    modul.ects,
                    modul.status,
                    modul.note,
                    modul.lernstunden,
                    modul.stunden_pro_ects,
                ),
            )
        self._populate_goals(self.dashboard_data)

    def _update_summary(self) -> None:
        # Die Kennzahlen oben im Dashboard kommen ebenfalls aus dem DTO.
        data = self.controller.lade_dashboard_daten()
        self.summary_labels["Fortschritt"].config(text=data.fortschritt)
        self.summary_labels["ECTS"].config(text=data.ects)
        self.summary_labels["Notendurchschnitt"].config(text=data.notendurchschnitt)
        self.summary_labels["Lernstunden"].config(text=data.lernstunden)

    def _populate_goals(self, data: DashboardDataDTO) -> None:
        # Ziel-Labels werden bei jeder Aktualisierung neu aufgebaut.
        for label in self.goal_labels:
            label.destroy()
        self.goal_labels.clear()

        if not data.ziele:
            label = ttk.Label(self.goals_frame, text="Keine Ziele hinterlegt")
            label.pack(anchor="w", pady=4)
            self.goal_labels.append(label)
            return

        for ziel in data.ziele:
            label = ttk.Label(
                self.goals_frame,
                text=f"{ziel.bezeichnung}\nZiel: {ziel.zielwert}\nAktuell: {ziel.aktueller_wert}\nStatus: {ziel.status}",
                justify="left",
            )
            label.pack(anchor="w", pady=8)
            self.goal_labels.append(label)

    def _save_data(self) -> None:
        # Die View löst nur das Speichern aus. Der eigentliche Dateizugriff
        # passiert über Controller und Repository.
        self.controller.speichere_daten()
        messagebox.showinfo("Gespeichert", "Die Beispieldaten wurden unter data/study_data.json gespeichert.")


DashboardApp = DashboardView
