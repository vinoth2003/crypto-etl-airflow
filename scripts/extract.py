import logging
import requests
import pandas as pd
import os

logging.basicConfig(level=logging.INFO)

def extract_coin_data():

    try:
        logging.info("Starting extraction...")

        url = "https://api.coingecko.com/api/v3/coins/markets"

        params = {
            "vs_currency": "usd",
            "per_page": 10,
            "page": 1
        }

        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        df = pd.DataFrame(response.json())

        os.makedirs("/opt/airflow/data", exist_ok=True)

        df.to_csv(
            "/opt/airflow/data/raw_coin_data.csv",
            index=False
        )

        logging.info(f"Extracted {len(df)} rows")

        return "Extraction successful"

    except Exception as e:
        logging.error(str(e))
        raise