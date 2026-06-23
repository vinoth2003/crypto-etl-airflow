import pandas as pd
import psycopg2

def load_to_postgres():

    df = pd.read_csv(
        "/opt/airflow/data/transformed_coin_data.csv"
    )

    conn = psycopg2.connect(
        host="host.docker.internal",
        port=5432,
        database="etl_project",
        user="postgres",
        password="postgres"
    )

    cursor = conn.cursor()

    insert_query = """
    INSERT INTO coin_prices
    (
        coin_name,
        symbol,
        current_price,
        market_cap,
        total_volume,
        last_updated
    )
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    for _, row in df.iterrows():
        cursor.execute(
            insert_query,
            (
                row["coin_name"],
                row["symbol"],
                row["current_price"],
                row["market_cap"],
                row["total_volume"],
                row["last_updated"]
            )
        )

    conn.commit()

    cursor.close()
    conn.close()

    return f"Loaded {len(df)} rows"