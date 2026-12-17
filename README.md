# Project_Group

* ในการทำงานทุกคนต้องมี branch ของตัวเองเท่านั้นห้ามทำใน main *

* ส่วนพวกโค้ดเตือนความจำ เช่นลง venv หรือติดตั้งอะไรพื้นฐานก็วางลงใน README.md ได้เลยนะ

## Data models

The dbt models are organized into `models/staging` and `models/warehouse`.
Load the CSV files in `raw_data/` as tables in the database schema `raw_data`
before running the models. The staging source table names are the CSV filenames
without the `.csv` extension.
