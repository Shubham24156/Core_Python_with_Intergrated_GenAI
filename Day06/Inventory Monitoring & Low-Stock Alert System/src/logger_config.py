import logging
import os

from config import LOG_FILE_PATH


def setup_logger():
    logger = logging.getLogger("SmartInventory")
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

        os.makedirs(os.path.dirname(LOG_FILE_PATH), exist_ok=True)

        file_handler = logging.FileHandler(LOG_FILE_PATH, encoding="utf-8", delay=True)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    return logger
