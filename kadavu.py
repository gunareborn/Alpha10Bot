# run_once_locally.py
import robin_stocks.robinhood as rh
import base64
import os
import requests
import config


def update_and_redeploy_render(service_id: str, api_key: str, n: str):
    """Update ROBINHOOD_SESSION env var and trigger redeploy for a Render service."""
    if not service_id or not api_key:
        print("⚠️ Missing Render service_id or api_key, skipping...")
        return

    # Step 1: Update Render env var
    url = f"https://api.render.com/v1/services/{service_id}/env-vars/N"
    headers = {
        "authorization": f"Bearer {api_key}",
        "accept": "application/json",
        "content-type": "application/json",
    }
    payload = {"value": n}

    try:
        r = requests.put(url, headers=headers, json=payload, timeout=30)
        r.raise_for_status()
        print(f"✅ Updated ROBINHOOD_SESSION for service {service_id}")
    except Exception as ex:
        print(f"❌ Failed to update env var for service {service_id}: {ex}")
        return

    # Step 2: Trigger redeploy
    redeploy_url = f"https://api.render.com/v1/services/{service_id}/deploys"
    try:
        r = requests.post(redeploy_url, headers=headers, timeout=30)
        r.raise_for_status()
        deploy_id = r.json().get("id", "unknown")
        print(f"🚀 Service {service_id} redeploy triggered: {deploy_id}")
    except Exception as ex:
        print(f"❌ Failed to trigger redeploy for service {service_id}: {ex}")


if __name__ == "__main__":  # ✅ Proper entry point
    # Login from your trusted home IP
    print("Logging into Robinhood...")
    rh.login(config.RH_EMAIL, config.RH_PASSWORD, store_session=True)
    print("✅ Login successful")

    # Read the saved pickle file
    pickle_path = os.path.expanduser("~/.tokens/robinhood.pickle")

    with open(pickle_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")

    print("✅ Session encoded")

    # Update both Render services
    update_and_redeploy_render(
        service_id=config.RS_ID_Both_Bot,
        api_key=config.RENDER_Reborn,
        n=encoded
    )

    update_and_redeploy_render(
        service_id=config.RS_ID_Pos_Sell_Bot,
        api_key=config.RENDER_Reborn,
        n=encoded
    )

    update_and_redeploy_render(
        service_id=config.RS_ID_Option_TM_BOT,
        api_key=config.RENDER_Reborn,
        n=encoded
    )

    update_and_redeploy_render(
        service_id=config.RS_ID_Both_Bot_CBI,
        api_key=config.RENDER_CBI,
        n=encoded
    )
    print("=" * 60)
    print("ROBINHOOD_SESSION has been updated on all the three Render services")
    print("=" * 60)
