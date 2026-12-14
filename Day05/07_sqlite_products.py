# SQLite is included in Python; use parameters for inserted values.
import sqlite3
from pathlib import Path
path = Path(__file__).resolve().parent / 'products.db'
with sqlite3.connect(path) as conn:
    conn.execute('CREATE TABLE IF NOT EXISTS product (pid INTEGER PRIMARY KEY, pname TEXT, pcost INTEGER)')
    rows = [(101, 'pA', 1000), (102, 'pB', 2000), (103, 'pC', 3000), (104, 'pD', 4000), (105, 'pE', 5000)]
    conn.executemany('INSERT OR REPLACE INTO product VALUES (?, ?, ?)', rows)
    cur = conn.execute('SELECT * FROM product ORDER BY pid')
    print('fetchone:', cur.fetchone())
    cur = conn.execute('SELECT * FROM product ORDER BY pid')
    print('fetchmany(3):', cur.fetchmany(3))
    cur = conn.execute('SELECT * FROM product ORDER BY pid')
    print('fetchall:', cur.fetchall())
    for row in conn.execute('SELECT * FROM product ORDER BY pid'):
        print('Iterated:', row)
print('Database:', path.name)
