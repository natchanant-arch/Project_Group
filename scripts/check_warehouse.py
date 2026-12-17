"""
ตรวจคลังข้อมูล Olist (Project_Group) หลังรัน dbt:
จำนวนแถว คีย์ที่ต้องไม่ซ้ำ และยอดขายในคลังเทียบกับต้นทาง

    python scripts/check_warehouse.py
"""
import sys
from pathlib import Path

import duckdb

# ให้พิมพ์ภาษาไทยได้บน Windows ทุกรุ่น
sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "project_group.duckdb"

# คีย์ที่ต้องไม่ซ้ำและไม่ว่าง 
UNIQUE_KEYS = [
    ("staging.stg_customers", "customer_id"),
    ("staging.stg_geolocation", "geolocation_zip_code_prefix"),
    ("staging.stg_order_items", "order_item_id"),
    ("staging.stg_order_payments", "order_id"),
    ("staging.stg_order_reviews", "review_id"),
    ("staging.stg_orders", "order_id"),
    ("staging.stg_product_category_name_translation", "product_category_name"),
    ("staging.stg_products", "product_id"),
    ("staging.stg_sellers", "seller_id"),
    ("warehouse.dim_customer", "customer_key"),
    ("warehouse.dim_customer", "customer_id"),
    ("warehouse.dim_product", "product_key"),
    ("warehouse.dim_product", "product_id"),
    ("warehouse.dim_seller", "seller_key"),
    ("warehouse.dim_seller", "seller_id"),
    ("warehouse.dim_date", "date_key"),
]
# ตารางในคลังข้อมูลที่ต้องมีเมื่อทำครบทุกขั้น
EXPECTED_TABLES = [
    "warehouse.dim_customer",
    "warehouse.dim_date",
    "warehouse.dim_product",
    "warehouse.dim_seller",
    "warehouse.fact_sales",
]


def scalar(con, sql):
    return con.execute(sql).fetchall()[0][0]


def main() -> None:
    if not DB_PATH.exists():
        print(f"ไม่พบไฟล์ฐานข้อมูล: {DB_PATH}")
        return

    con = duckdb.connect(str(DB_PATH), read_only=True)

    print("1) จำนวนแถวของแต่ละตาราง")
    tables = con.execute(
        """
        SELECT table_schema, table_name, table_type
        FROM information_schema.tables
        WHERE table_schema IN ('raw', 'staging', 'warehouse')
        ORDER BY CASE table_schema WHEN 'raw' THEN 1 WHEN 'staging' THEN 2 ELSE 3 END,
                 table_name
        """
    ).fetchall()
    found = set()
    for schema, name, kind in tables:
        full = f"{schema}.{name}"
        found.add(full)
        n = scalar(con, f'SELECT COUNT(*) FROM "{schema}"."{name}"')
        kind_label = "view" if kind == "VIEW" else "table"
        print(f"  {full:<38} {kind_label:<6} {n:>8,}")

    print("\n2) คีย์ที่ต้องไม่ซ้ำและไม่ว่าง")
    for table, col in UNIQUE_KEYS:
        if table not in found:
            continue
        cols = [r[0] for r in con.execute(f"DESCRIBE {table}").fetchall()]
        if col not in cols:
            print(f"  {table + '.' + col:<50} ยังไม่มีคอลัมน์นี้")
            continue
        dup = scalar(con, f'SELECT COUNT(*) - COUNT(DISTINCT "{col}") FROM {table} WHERE "{col}" IS NOT NULL')
        nul = scalar(con, f'SELECT COUNT(*) FROM {table} WHERE "{col}" IS NULL')
        result = "ผ่าน" if dup == 0 and nul == 0 else f"ไม่ผ่าน (ซ้ำ {dup:,} แถว · ว่าง {nul:,} แถว)"
        print(f"  {table + '.' + col:<50} {result}")

    missing = [t for t in EXPECTED_TABLES if t not in found]
    if missing:
        print("\nยังไม่มีตาราง: " + ", ".join(sorted(missing)))
        con.close()
        return

    print("\n3) ยอดขาย (ราคาสินค้ารวม): ต้นทาง เทียบกับ คลัง")
    if "raw.olist_order_items_dataset" in found:
        src = scalar(con, "SELECT SUM(price) FROM raw.olist_order_items_dataset")
        fact_cols = [r[0] for r in con.execute("DESCRIBE warehouse.fact_sales").fetchall()]
        
        # เช็กชื่อคอลัมน์ยอดขายใน fact_sales อัตโนมัติ
        amount_col = next((c for c in ["price", "net_amount", "total_amount", "sales_amount"] if c in fact_cols), None)
        if amount_col:
            dw = scalar(con, f'SELECT SUM("{amount_col}") FROM warehouse.fact_sales')
            print(f"  raw.olist_order_items_dataset (price) {src:>14,.2f}")
            print(f"  warehouse.fact_sales ({amount_col:<13}) {dw:>14,.2f}")
            print("  " + ("ตรงกัน" if abs(src - dw) < 0.01 else "ไม่ตรงกัน — ตรวจคีย์ซ้ำใน dimension และ JOIN ใน fact_sales"))
        else:
            print(f"  ยังไม่พบคอลัมน์ยอดขายใน fact_sales (คอลัมน์ที่มี: {', '.join(fact_cols)})")

    print("\n4) คีย์ใน fact_sales ที่ว่าง (ควรเป็น 0 ทุกคอลัมน์)")
    keys = ["order_date_key", "date_key", "customer_key", "product_key", "seller_key"]
    fact_cols = [r[0] for r in con.execute("DESCRIBE warehouse.fact_sales").fetchall()]
    for k in keys:
        if k in fact_cols:
            n = scalar(con, f'SELECT COUNT(*) FROM warehouse.fact_sales WHERE "{k}" IS NULL')
            print(f"  {k:<20} {n:,}")

    con.close()


if __name__ == "__main__":
    main()