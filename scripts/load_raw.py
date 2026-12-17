"""Load Olist CSV files into the root DuckDB database."""
from pathlib import Path

import duckdb


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "raw_data"
DB_PATH = ROOT / "project_group.duckdb"

SOURCES = {
    "olist_customers_dataset": "olist_customers_dataset.csv",
    "olist_geolocation_dataset": "olist_geolocation_dataset.csv",
    "olist_order_items_dataset": "olist_order_items_dataset.csv",
    "olist_order_payments_dataset": "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset": "olist_order_reviews_dataset.csv",
    "olist_orders_dataset": "olist_orders_dataset.csv",
    "olist_products_dataset": "olist_products_dataset.csv",
    "olist_sellers_dataset": "olist_sellers_dataset.csv",
    "product_category_name_translation": "product_category_name_translation.csv",
}


def main() -> None:
    con = duckdb.connect(str(DB_PATH))
    con.execute("CREATE SCHEMA IF NOT EXISTS raw")

    print(f"Loading data into {DB_PATH.name}")
    for table, relative_path in SOURCES.items():
        csv_path = DATA_DIR / relative_path
        if not csv_path.exists():
            raise FileNotFoundError(f"CSV not found: {csv_path}")

        con.execute(
            f"""
            CREATE OR REPLACE TABLE raw.{table} AS
            SELECT *
            FROM read_csv('{csv_path.as_posix()}', header = true)
            """
        )
        count = con.execute(f"SELECT COUNT(*) FROM raw.{table}").fetchone()[0]
        print(f" raw.{table:<22} {count:>6,} rows")

    con.close()
    print("Raw data loaded. Run dbt run next.")


if __name__ == "__main__":
    main()
