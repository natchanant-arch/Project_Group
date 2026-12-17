# Project_Group

* ในการทำงานทุกคนต้องมี branch ของตัวเองเท่านั้นห้ามทำใน main *

* ส่วนพวกโค้ดเตือนความจำ เช่นลง venv หรือติดตั้งอะไรพื้นฐานก็วางลงใน README.md ได้เลยนะ

## dbt

The project loads the Olist CSV files in `raw_data/`, stages them in the
`staging` schema, and builds the analytics models in the `warehouse` schema.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python scripts/load_raw.py
dbt run
dbt test
```
ลิ้ง scrum https://kkumail-my.sharepoint.com/:x:/p/thanakorn_phon/cQphTyRxuJHrSpRbaMhbXlngEgUD2aaqGsxZFhljhTsAdcQTaA
