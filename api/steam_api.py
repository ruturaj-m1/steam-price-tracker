from api.api_client import APIClient
from api.validators import SteamAPIValidator
from config.config import Config
from utils.logger import Logger
from utils.retry import retry

logger = Logger.get_logger()

class SteamAPI(APIClient):

    def __init__(self):
        super().__init__()
        self.base_url = Config.settings["steam"]["api_url"]
        self.country = Config.settings["steam"].get("country", "us")
        self._cache: dict = {}

    @retry(retries=3, delay=2)
    def get_game_details(self, app_id: str):
        if app_id in self._cache:
            return self._cache[app_id]

        response = self.get(self.base_url, params = {"appids": app_id, "cc": self.country})
        SteamAPIValidator.validate_status(response)
        data = response.json()
        SteamAPIValidator.validate_response(data)
        SteamAPIValidator.validate_success(data, app_id)
        logger.info(f"Game Details Retrieved: {app_id}")
        result = data[app_id]["data"]
        self._cache[app_id] = result
        return result

    def clear_cache(self):
        self._cache.clear()

    def get_price_overview(self, app_id: str):
        game = self.get_game_details(app_id)
        price = game.get("price_overview")
        SteamAPIValidator.validate_price(price)
        SteamAPIValidator.validate_currency(price)
        return price

    def get_current_price(self, app_id: str):
        return self.get_price_overview(app_id)["final_formatted"]

    def get_original_price(self, app_id: str):
        return self.get_price_overview(app_id)["initial_formatted"]

    def get_discount_percent(self, app_id: str):
        return self.get_price_overview(app_id)["discount_percent"]

    def get_currency(self, app_id: str):
        return self.get_price_overview(app_id)["currency"]
