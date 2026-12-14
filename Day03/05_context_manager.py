# with automatically closes files, even if an exception occurs
from pathlib import Path
folder = Path(__file__).resolve().parent
with open(folder / 'emp.csv', 'r', encoding='utf-8') as fobj:
    for line in fobj:
        print(line.strip())
with open(folder / 'r2.log', 'w', encoding='utf-8') as wobj:
    for number in range(1, 5):
        wobj.write(f'data-{number}\n')
print('Created r2.log')
