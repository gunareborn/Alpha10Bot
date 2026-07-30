import os
import robin_stocks.robinhood as rh

import config
from auth import login
from logging_config import get_logger

logger = get_logger("trade")

def get_buying_power() -> float:
    try:
        profile = rh.load_account_profile(account_number=config.RH_ACCOUNT)
        buying_power = float(profile.get("buying_power", 0))
        logger.info(f"✅ Buying power fetched: {buying_power}")
        return buying_power
        # return float(profile.get("buying_power", 0))
    except Exception as e:
        # login()
        # profile = rh.load_account_profile(account_number=config.RH_ACCOUNT)
        logger.error(f"❌ Failed to fetch buying power: {e}", exc_info=True)
        # return float(profile.get("buying_power", 0))
        return 0.0


def place_order(symbol: str, price: float, action: str) -> dict:
    buying_power = get_buying_power()
    try:
        qty = int(min(buying_power, config.MAX_ORDER_VALUE) / float(price))
    except Exception as e:
        logger.error(f"❌ Failed to calculate qty for {symbol} at {price}: {e}")
        return {"status": "error", "message": str(e)}

    if qty <= 0:
        logger.warning(f"⚠️ Insufficient buying power for {symbol} at {price}")
        return {"status": "error", "message": "Insufficient buying power"}

    response = rh.order_buy_market(symbol, qty, account_number=config.RH_ACCOUNT)
    logger.info(f"🆕 BUY {symbol}: {qty} shares @ ~{price}")

    if response:
        logger.info(f"✅ Order placed — {symbol} x{qty}: {response}")
        return {"status": "ok", "message": response}

    logger.error(f"❌ Order failed for {symbol}")
    return {"status": "error", "message": f"Order failed for {symbol}"}
