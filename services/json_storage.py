from repositories.json_dashboard_repository import JsonDashboardRepository


class JsonStorage(JsonDashboardRepository):
    """Kompatibilitätsklasse für ältere Importe.

    Die eigentliche Repository-Implementierung liegt in
    `repositories.json_dashboard_repository.JsonDashboardRepository`.
    """
