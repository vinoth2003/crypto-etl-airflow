import pandas as pd

def transform_coin_data():

    df = pd.read_csv(
        "/opt/airflow/data/raw_coin_data.csv"
    )

    df = df[
        [
            "name",
            "symbol",
            "current_price",
            "market_cap",
            "total_volume",
            "last_updated"
        ]
    ]

    df.columns = [
        "coin_name",
        "symbol",
        "current_price",
        "market_cap",
        "total_volume",
        "last_updated"
    ]

    df["last_updated"] = pd.to_datetime(
        df["last_updated"]
    )

    df.fillna(0, inplace=True)

    df.to_csv(
        "/opt/airflow/data/transformed_coin_data.csv",
        index=False
    )

    return "Transformation complete"