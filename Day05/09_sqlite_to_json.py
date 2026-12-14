# Convert database records to JSON and back.
import json
import sqlite3
from pathlib import Path
path = Path(__file__).resolve().parent / 'emp.db'
with sqlite3.connect(path) as conn:
    conn.execute('CREATE TABLE IF NOT EXISTS emp (eid INTEGER PRIMARY KEY, ename TEXT, edept TEXT, eplace TEXT, ecost INTEGER)')
    records = conn.execute('SELECT * FROM emp ORDER BY eid').fetchall()
json_text = json.dumps(records, indent=4)
print('JSON:', json_text)
restored = json.loads(json_text)
print('Restored Python records:', restored)
# Run 08_task_employee_csv_database.py first to populate the table.
