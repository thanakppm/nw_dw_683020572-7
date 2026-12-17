# คลังข้อมูล Northwind

โปรเจคตัวอย่างคลังข้อมูล (Data Warehouse) สำหรับข้อมูลการขาย Northwind จาก 2 ระบบ ได้แก่ระบบขายปัจจุบันและระบบเดิม ใช้ **Python** โหลดข้อมูล CSV, **DuckDB** จัดเก็บข้อมูล และ **dbt** แปลงข้อมูลเป็นคลังข้อมูลแบบ Star Schema พร้อมแอป **Streamlit** สำหรับดูตารางในแต่ละชั้น

## โครงสร้างข้อมูล

ข้อมูลไหลผ่าน 3 ชั้น:

1. **raw** — ตารางที่โหลดจาก CSV โดยคงข้อมูลต้นทางไว้
2. **staging** — ปรับชื่อคอลัมน์และชนิดข้อมูลให้เป็นมาตรฐาน
3. **warehouse** — ตารางมิติ (`dim_*`) และตารางข้อเท็จจริงยอดขาย (`fact_sales`)

ข้อมูลต้นทางอยู่ใน `data/raw/` (ระบบปัจจุบัน) และ `data/legacy/` (ระบบเดิม) ฐานข้อมูล DuckDB ที่ใช้ในโปรเจคคือ `northwind.duckdb`

## สิ่งที่ต้องมี

- Python
- Git (ถ้าต้องการ clone โปรเจค)

แพ็กเกจที่ใช้ติดตั้งได้จาก `requirements.txt`: DuckDB, dbt-duckdb และ Streamlit

## ติดตั้งและเตรียมฐานข้อมูล

เปิด Terminal ที่โฟลเดอร์โปรเจค แล้วสร้างและเปิดใช้งาน virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

บน Windows PowerShell ให้ใช้คำสั่งเปิดใช้งานนี้แทน:

```powershell
.\.venv\Scripts\Activate.ps1
```

ติดตั้งแพ็กเกจ:

```bash
python -m pip install -r requirements.txt
```

โหลดไฟล์ CSV เข้าสู่ schema `raw` ใน DuckDB:

```bash
python scripts/data_extract.py
```

สร้างโมเดลในชั้น staging และ warehouse พร้อมรันทดสอบ dbt:

```bash
dbt build
```

`dbt build` ทำงานแปลงข้อมูลและทดสอบโมเดลตามการตั้งค่าในโปรเจค โดยข้อมูลที่โหลดและผลลัพธ์จะอยู่ใน `northwind.duckdb`

## คำสั่งที่ใช้บ่อย

ตรวจจำนวนแถว คีย์ และยอดขายเทียบระหว่างต้นทางกับคลัง:

```bash
python scripts/check_warehouse.py
```

ไฟล์ SQL ใน `tests/` เป็น dbt tests ไม่ใช่ไฟล์ Python จึงไม่ควรรันด้วย `python` ใช้คำสั่งนี้เพื่อทดสอบว่า `net_amount` ไม่ติดลบ (ต้องสร้างโมเดลด้วย `dbt build` ก่อน):

```bash
dbt test --select assert_net_amount_not_negative
```

รัน SQL โดยส่งคำสั่งตรง ๆ:

```bash
python scripts/query.py "SELECT * FROM warehouse.fact_sales LIMIT 5"
```

หรือรัน SQL จากไฟล์ เช่น:

```bash
python scripts/query.py q1_revenue_by_category_year.sql
```

ไฟล์ `q1_...sql` ถึง `q5_...sql` ที่โฟลเดอร์หลักเป็นตัวอย่างคำถามวิเคราะห์ยอดขาย

เปิดแอปแสดงตารางในชั้น raw, staging และ warehouse:

```bash
streamlit run app2.py
```

แอปจะอ่าน `northwind.duckdb` แบบอ่านอย่างเดียว หากยังไม่มีฐานข้อมูล ให้รันขั้นตอนโหลด CSV และ `dbt build` ก่อน

## โฟลเดอร์และไฟล์สำคัญ

- `data/` — ไฟล์ CSV ต้นทาง
- `models/staging/` — โมเดล dbt สำหรับชั้น staging
- `models/warehouse/` — โมเดล dimension และ fact
- `tests/` — การทดสอบคุณภาพข้อมูลด้วย dbt
- `scripts/data_extract.py` — โหลด CSV เข้า DuckDB
- `scripts/check_warehouse.py` — ตรวจสอบผลลัพธ์ของคลัง
- `scripts/query.py` — รัน SQL กับ DuckDB
- `app2.py` — แอป Streamlit สำหรับสำรวจตาราง
- `profiles.yml` — การเชื่อมต่อ dbt กับ DuckDB
- `CRITERIA.md` — รายละเอียดกติกาการแปลงและเกณฑ์ตรวจข้อมูล
