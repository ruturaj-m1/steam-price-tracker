import requests

from config.config import Config
from utils.logger import Logger

logger = Logger.get_logger()

class APIClient:

    def __init__(self):
        self.session = requests.Session()
        self.timeout = Config.settings["api"]["timeout"]

    def get(self, url: str, params: dict = None):
        logger.info(f"GET Request -> {url}")

        try:
            response = self.session.get(url=url, params=params, timeout=self.timeout)
            response.raise_for_status()
            logger.info(f"Status Code -> {response.status_code}")
            return response

        except requests.exceptions.RequestException as e:
            logger.error(e)
            raise

    def post(self, url: str, json: dict = None):
        logger.info(f"POST Request -> {url}")

        try:
            response = self.session.post(url=url, json=json, timeout=self.timeout)
            response.raise_for_status()
            logger.info(f"Status Code -> {response.status_code}")
            return response

        except requests.exceptions.RequestException as e:
            logger.error(e)
            raise

    def close(self):
        self.session.close()