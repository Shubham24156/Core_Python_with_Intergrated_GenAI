# Task: load CSV into SQLite, search by department, append name:dept:cost to log.
import csv
import sqlite3
from pathlib import Path
folder = Path(__file__).resolve().parent
with sqlite3.connect(folder / 'emp.db') as conn:
    conn.execute('CREATE TABLE IF NOT EXISTS emp (eid INTEGER PRIMARY KEY, ename TEXT, edept TEXT, eplace TEXT, ecost INTEGER)')
    with (folder / 'emp.csv').open(newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)  # skips the header row correctly
        records = [(int(row['eid']), row['ename'], row['edept'], row['ecity'], int(row['ecost'])) for row in reader]
    conn.executemany('INSERT OR REPLACE INTO emp VALUES (?, ?, ?, ?, ?)', records)
    dept = input('Enter a search dept: ').strip()
    matches = conn.execute('SELECT eid, ename, edept, eplace, ecost FROM emp WHERE lower(edept) = lower(?) ORDER BY eid', (dept,)).fetchall()
    with (folder / 'r1.log').open('a', encoding='utf-8') as log:
        for eid, name, department, place, cost in matches:
            print(eid, name, department, place, cost)
            log.write(f'{name}:{department}:{cost}\n')
    print('Matched records:', len(matches))
print('Saved to emp.db and appended matches to r1.log')
