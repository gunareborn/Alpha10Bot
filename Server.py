import time
from flask import Flask, request, jsonify
from trade import place_order
from logging_config import get_logger
from auth import login

app = Flask("server")
logger = get_logger()


with app.app_context():
    try:
        login()
        logger.info("✅ Logged in to Robinhood successfully.")
    except Exception as e:
        logger.error(f"❌ Login failed: {e}", exc_info=True)


@app.route("/")
def home():
    return "Server is running!"


@app.route("/health")
def health():
    return "OK", 200


@app.route("/webhook", methods=["POST"])
def webhook():
    """Handle TradingView alerts — format: SYMBOL_ACTION_PRICE"""
    start_time = time.time()
    try:
        data = request.data.decode("utf-8").strip()
        symbol, action, price = data.split("_")
        logger.info(f"📩 Received alert: {symbol} {action} {price}")
        result = place_order(symbol, float(price), action.lower())

        elapsed_ms = (time.time() - start_time) * 1000
        logger.info(f"✅ {symbol} order placed in {elapsed_ms:.2f}ms — {result}")

        return jsonify({"status": "ok", "order_response": result, "execution_ms": elapsed_ms})

    except Exception as e:
        logger.error(f"❌ Webhook failed: {e}", exc_info=True)
        return jsonify({"status": "error", "message": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)