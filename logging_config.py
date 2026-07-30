# logging_config.py

import logging
import sys


def get_logger(name="logging_config"):
    logger = logging.getLogger(name)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)

        formatter = logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        logger.propagate = False

        # Silence noisy loggers (Gunicorn, Flask, requests, urllib3)
        for noisy in ["gunicorn.error", "gunicorn.access", "werkzeug", "urllib3"]:
            noisy_logger = logging.getLogger(noisy)
            noisy_logger.setLevel(logging.ERROR)
            noisy_logger.propagate = False
    return logger