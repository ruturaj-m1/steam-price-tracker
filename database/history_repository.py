from datetime import datetime

from database.json_store import JsonStore
from utils.logger import Logger

logger = Logger.get_logger()

class HistoryRepository:
    """
    Stores price-history entries as dictionaries in
    ``data/price_history.json``.
    """

    def __init__(self):
        self.store = JsonStore("price_history.json")

    def save_price_history(
        self,
        app_id: str,
        current_price: float,
        discount: int,
    ) -> dict:

        entry = self.store.insert({
            "app_id": app_id,
            "current_price": current_price,
            "discount": discount,
            "checked_at": datetime.utcnow().isoformat(),
        })
        logger.info(f"Price history saved for {app_id}")
        return entry

    def get_price_history(self, app_id: str) -> list[dict]:
        rows = self.store.find(app_id=app_id)
        rows.sort(key=lambda r: r.get("checked_at", ""), reverse=True)
        return rows

    def get_latest_price(self, app_id: str) -> dict | None:
        history = self.get_price_history(app_id)
        return history[0] if history else None

    def delete_history(self, app_id: str) -> None:
        removed = self.store.delete(app_id=app_id)
        logger.info(f"Deleted {removed} history rows for {app_id}")

    def close(self) -> None:
        return None
