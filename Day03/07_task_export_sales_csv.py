# Task: print matching lines and save them to s1.csv
from pathlib import Path
folder = Path(__file__).resolve().parent
with open(folder / 'emp.csv', 'r', encoding='utf-8') as fobj:
    with open(folder / 's1.csv', 'w', encoding='utf-8') as wobj:
        for line in fobj:
            if 'sales' in line:
                print(line.strip())
                wobj.write(line)
print('Saved matching records in s1.csv')
