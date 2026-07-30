# auth.py

import os
import robin_stocks.robinhood as rh
import base64

import config
from logging_config import get_logger

logger = get_logger("auth")


def login():
    logger.info("Logging into Robinhood...")

    e = config.RH_EMAIL
    d = config. RH_PASSWORD
    if not e or not d:
        raise ValueError("RH_USERNAME or RH_PASSWORD not set in environment")

    def load_session():
        """Call this on Render before login"""
        encoded = config.RH_SESSION

        if not encoded:
            logger.info("⚠️ No ROBINHOOD_SESSION env var found")
            return False

        # Recreate the pickle file from env variable
        pickle_path = os.path.expanduser("~/.tokens/robinhood.pickle")
        os.makedirs(os.path.dirname(pickle_path), exist_ok=True)

        with open(pickle_path, "wb") as f:
            f.write(base64.b64decode(encoded))

        logger.info("✅ Session file restored from env var")
        return True

    # Your login flow
    load_session()  # restore pickle file first
    login_response = rh.login(e, d, store_session=True)  # will reuse restored pickle file
    logger.info("✅ Logged in successfully")

    if not login_response:
        raise Exception("Robinhood login failed")

    logger.info("✅ Logged in successfully")


def logout():
    rh.logout()
    logger.info("Logged out successfully.")
