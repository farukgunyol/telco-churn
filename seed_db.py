import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.dialects.postgresql import insert


engine = create_engine(os.getenv(
    "DATABASE_URL", "postgresql+psycopg://admin:churn_demo_local@127.0.0.1:5433/churn_db",
))
CSV_PATH = Path(__file__).resolve().parent / "data" / "churn.csv"
COLUMNS = (
    "customer_id", "gender", "senior_citizen", "partner", "dependents",
    "tenure", "phone_service", "multiple_lines", "internet_service",
    "online_security", "online_backup", "device_protection", "tech_support",
    "streaming_tv", "streaming_movies", "contract", "paperless_billing",
    "payment_method", "monthly_charges", "total_charges", "churn",
)

CREATE_CUSTOMERS = """
CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    gender VARCHAR(10), senior_citizen INT, partner VARCHAR(5), dependents VARCHAR(5),
    tenure INT, phone_service VARCHAR(5), multiple_lines VARCHAR(25),
    internet_service VARCHAR(20), online_security VARCHAR(25), online_backup VARCHAR(25),
    device_protection VARCHAR(25), tech_support VARCHAR(25), streaming_tv VARCHAR(25),
    streaming_movies VARCHAR(25), contract VARCHAR(20), paperless_billing VARCHAR(5),
    payment_method VARCHAR(35), monthly_charges DOUBLE PRECISION,
    total_charges DOUBLE PRECISION, churn VARCHAR(5) CHECK (churn IN ('Yes', 'No'))
)
"""


def insert_customers(table, connection, keys, rows):
    statement = insert(table.table).values([dict(zip(keys, row)) for row in rows])
    # CSV yeniden yüklenirse aynı müşteri için yeni satır açılmaz.
    statement = statement.on_conflict_do_update(
        index_elements=["customer_id"],
        set_={key: statement.excluded[key] for key in keys if key != "customer_id"},
    )
    return connection.execute(statement).rowcount


def setup_database():
    customers = pd.read_csv(CSV_PATH)
    customers.columns = list(COLUMNS)
    customers["total_charges"] = pd.to_numeric(customers["total_charges"], errors="coerce").fillna(0)

    with engine.begin() as connection:
        connection.execute(text(CREATE_CUSTOMERS))
        customers.to_sql(
            "customers", connection, if_exists="append", index=False,
            chunksize=500, method=insert_customers,
        )
    print(f"{len(customers)} müşteri kaydı PostgreSQL'e aktarıldı.")


if __name__ == "__main__":
    setup_database()
