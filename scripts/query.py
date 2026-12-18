
"""
รันคำสั่ง SQL กับคลังข้อมูล Olist แล้วพิมพ์ผลเป็นตาราง

    python scripts/query.py "SELECT * FROM warehouse.dim_product LIMIT 5"

    python scripts/query.py queries/q1_total_sales.sql
"""
import sys
from pathlib import Path

import duckdb

# ให้พิมพ์ภาษาไทยได้บน Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "project_group.duckdb"


def main() -> None:

    # ตรวจสอบว่ามีการส่งคำสั่ง SQL หรือไม่
    if len(sys.argv) != 2:
        sys.exit(__doc__)

    arg = sys.argv[1]
    sql = arg

    # กรณีเรียกใช้ไฟล์ .sql
    if Path(arg).suffix.lower() == ".sql":

        sql_path = Path(arg)

        # รองรับทั้ง path จากตำแหน่งปัจจุบันและจากโฟลเดอร์หลัก
        if not sql_path.is_absolute() and not sql_path.exists():
            sql_path = ROOT / sql_path

        if not sql_path.is_file():
            sys.exit(f"ไม่พบไฟล์ SQL: {sql_path}")

        sql = sql_path.read_text(encoding="utf-8")

    # ตรวจสอบคำสั่ง SQL ว่าง
    if not sql.strip():
        sys.exit("ไม่พบคำสั่ง SQL ที่ต้องการรัน")

    # ตรวจสอบไฟล์ฐานข้อมูล
    if not DB_PATH.exists():
        sys.exit(f"ไม่พบไฟล์ฐานข้อมูล: {DB_PATH}")

    # เชื่อมต่อ DuckDB แบบอ่านอย่างเดียว
    con = duckdb.connect(str(DB_PATH), read_only=True)

    try:
        result = con.execute(sql)

        # ตรวจสอบว่าคำสั่งมีผลลัพธ์หรือไม่
        if result.description is None:
            print("คำสั่ง SQL ทำงานเรียบร้อย")
            return

        # ดึงชื่อคอลัมน์และข้อมูล
        columns = [d[0] for d in result.description]
        rows = result.fetchall()

        # แปลงข้อมูลเป็นข้อความ
        cells = [
            ["" if v is None else str(v) for v in row]
            for row in rows
        ]

        # คำนวณความกว้างของแต่ละคอลัมน์
        widths = [
            max([len(c)] + [len(r[i]) for r in cells])
            for i, c in enumerate(columns)
        ]

        # แสดงผลลัพธ์เป็นตาราง
        print("  ".join(c.ljust(w) for c, w in zip(columns, widths)))
        print("  ".join("-" * w for w in widths))

        for row in cells:
            print("  ".join(v.ljust(w) for v, w in zip(row, widths)))

        print(f"({len(rows):,} แถว)")

    except duckdb.Error as e:
        print(f"เกิดข้อผิดพลาดในการรัน SQL: {e}")
        sys.exit(1)

    finally:
        con.close()


if __name__ == "__main__":
    main()
