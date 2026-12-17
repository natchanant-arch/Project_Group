
"""Load Olist CSV files into DuckDB and validate raw data."""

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


def main():
    con = duckdb.connect(str(DB_PATH))

    try:
        con.execute("CREATE SCHEMA IF NOT EXISTS raw")

        print("Loading Olist data...")
        total_rows = 0

        # 1. Load CSV files and count rows
        for table, filename in SOURCES.items():
            csv_path = DATA_DIR / filename

            if not csv_path.exists():
                raise FileNotFoundError(f"CSV not found: {csv_path}")

            safe_path = csv_path.as_posix().replace("'", "''")

            con.execute(f"""
                CREATE OR REPLACE TABLE raw.{table} AS
                SELECT *
                FROM read_csv_auto('{safe_path}', header = true)
            """)

            count = con.execute(
                f"SELECT COUNT(*) FROM raw.{table}"
            ).fetchone()[0]

            total_rows += count
            print(f"raw.{table}: {count:,} rows")

        print("\nTotal rows:", f"{total_rows:,}")

        # 2. Check data types of order timestamp
        print("\n--- Order timestamp data type ---")

        print(con.execute("""
            DESCRIBE
            SELECT order_purchase_timestamp
            FROM raw.olist_orders_dataset
        """).fetchdf())

        # 3. Check product category values
        print("\n--- Product category counts ---")

        print(con.execute("""
            SELECT
                product_category_name,
                COUNT(*) AS total
            FROM raw.olist_products_dataset
            GROUP BY product_category_name
            ORDER BY total DESC
            
        """).fetchdf())

        print("\nRaw data loaded and validated.")

    finally:
        con.close()


if __name__ == "__main__":
    main()
