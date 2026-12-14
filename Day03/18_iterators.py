# iter(), next(), StopIteration, and automatic iteration
from pathlib import Path
iterator = iter('hello')
while True:
    try:
        print(next(iterator))
    except StopIteration:
        print('Iterator exhausted')
        break
for char in iter('hello'): print(char)
print(list(iter('hello')))
path = Path(__file__).resolve().parent / 'emp.csv'
with open(path, 'r', encoding='utf-8') as fobj:
    for line in fobj: print(line.strip())
with open(path, 'r', encoding='utf-8') as fobj:
    lines = list(fobj)
print('File lines:', len(lines))
with open(path, 'r', encoding='utf-8') as fobj:
    data = {'CSV': list(fobj)}
print('Dictionary CSV entries:', len(data['CSV']))
