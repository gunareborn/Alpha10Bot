# config.py

import os


def _get(key: str, default=None, required: bool = False):
    val = os.environ.get(key, default)
    if required and (val is None or str(val).strip() == ""):
        raise EnvironmentError(f"Required environment variable '{key}' is not set.")
    return val

# ── Robinhood credentials ────────────────────────────────────────────────────
RH_EMAIL    = _get("E",  required=True)
RH_PASSWORD = _get("D",  required=True)
RH_SESSION  = _get("N",  default="")        # base64-encoded pickle for session restore
RH_ACCOUNT  = _get("R",  default=None)      # account number (optional, uses default if unset)
MAX_ORDER_VALUE = float(_get("MAX_ORDER_VALUE", required=True))
# RH_EMAIL    = ""
# RH_PASSWORD = ""
# RH_SESSION  = ""      # base64-encoded pickle for session restore
# RH_ACCOUNT  = ""      # account number (optional, uses default if unset)
# MAX_ORDER_VALUE = float(1500)


# r = "" # long Term
# r = "" # long Term Apex
# r = "" # Short Calls
# r = "" # Short Puts
# r = "" # options

# RENDER_SERVICE_ID = os.getenv("RENDER_SERVICE_ID")
# RENDER_SERVICE_ID_TM = os.getenv("RENDER_SERVICE_ID_TM")
# RENDER_SERVICE_ID_1 = os.getenv("RENDER_SERVICE_ID_1")
# RENDER_API_KEY = os.getenv("RENDER_API_KEY")
# RENDER_API_KEY_1 = os.getenv("RENDER_API_KEY_1")

RS_ID_Both_Bot = ""
RS_ID_Pos_Sell_Bot = ""
RS_ID_Option_TM_BOT = ""
RS_ID_Both_Bot_CBI = ""

RENDER_Reborn = ""
RENDER_CBI = ""

