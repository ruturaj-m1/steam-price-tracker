import logging
import sys
from pathlib import Path

from config.config import Config

class Logger:
    _logger = None

    @classmethod
    def get_logger(cls):
        if cls._logger:
            return cls._logger
        log_file = Config.settings["logging"]["file"]
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        logger = logging.getLogger("steam-price-tracker")
        logger.setLevel(Config.settings["logging"]["level"])
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        file_handler = logging.FileHandler(
            log_file,
            encoding="utf-8"
        )
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)

        if not logger.handlers:
            logger.addHandler(file_handler)
            logger.addHandler(console_handler)
        cls._logger = logger
        return logger