# Read a source file and write it to a new destination file
from pathlib import Path
folder = Path(__file__).resolve().parent
source = folder / 'emp.csv'
destination = folder / 'ResultFile.txt'
with open(source, 'r', encoding='utf-8') as fobj:
    data = fobj.read()
with open(destination, 'w', encoding='utf-8') as wobj:
    wobj.write(data)
print(f'Copied {source.name} to {destination.name}')
