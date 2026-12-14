# read() returns one string; readlines() returns a list of lines
from pathlib import Path
path = Path(__file__).resolve().parent / 'emp.csv'
with open(path, 'r', encoding='utf-8') as fobj:
    text = fobj.read()
print('Whole file:\n', text)
with open(path, 'r', encoding='utf-8') as fobj:
    lines = fobj.readlines()
print('Number of lines:', len(lines))
print('Last three:', lines[-3:])
for line in lines:
    print(line.strip())
# File names may be case-sensitive. EMP.csv is not the same as emp.csv on Linux.
