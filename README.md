# Project_Group

* ในการทำงานทุกคนต้องมี branch ของตัวเองเท่านั้นห้ามทำใน main *

* ส่วนพวกโค้ดเตือนความจำ เช่นลง venv หรือติดตั้งอะไรพื้นฐานก็วางลงใน README.md ได้เลยนะ

## dbt

The project loads the Olist CSV files in `raw_data/` into `raw`. With the
current DuckDB target, dbt stages them in `main_staging` and builds analytics
models in `main_warehouse`.
The warehouse includes customer, seller, product, geolocation, and date
dimensions, with sales, payment, and review fact tables. Geolocation is
aggregated to one row per ZIP-code prefix; payments are at payment-sequence
grain, and reviews are at review-record grain.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python scripts/load_raw.py
dbt run
dbt test
```
ลิ้ง scrum https://kkumail-my.sharepoint.com/:x:/p/thanakorn_phon/cQphTyRxuJHrSpRbaMhbXlngEgUD2aaqGsxZFhljhTsAdcQTaA
