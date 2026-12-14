# findstr/grep-like search using the membership operator
from pathlib import Path
path = Path(__file__).resolve().parent / 'emp.csv'
with open(path, 'r', encoding='utf-8') as fobj:
    for line in fobj:
        if 'sales' in line:
            print(line.strip())
