from utils.logger import Logger

logger = Logger.get_logger()

class SteamAPIValidator:

    @staticmethod
    def validate_status(response):
        if response.status_code != 200:
            raise AssertionError(f"Expected 200, got {response.status_code}")
        logger.info("Status Code Validation Passed")

    @staticmethod
    def validate_response(data: dict):
        if not isinstance(data, dict):
            raise TypeError("API response must be a dictionary.")
        logger.info("Response Type Validation Passed")

    @staticmethod
    def validate_success(data: dict, app_id: str):
        if app_id not in data:
            raise AssertionError(f"{app_id} not found in response.")

        if not data[app_id]["success"]:
            raise AssertionError("Steam API returned success=False")
        logger.info("Success Validation Passed")

    @staticmethod
    def validate_price(price: dict):
        if not price:
            raise AssertionError("Price information not available.")

        required_keys = [
            "currency",
            "initial",
            "final",
            "discount_percent"
        ]

        for key in required_keys:
            if key not in price:
                raise AssertionError(f"Missing key: {key}")
        logger.info("Price Validation Passed")

    @staticmethod
    def validate_currency(price: dict):
        if not price.get("currency"):
            raise AssertionError("Currency not found.")
        logger.info("Currency Validation Passed")