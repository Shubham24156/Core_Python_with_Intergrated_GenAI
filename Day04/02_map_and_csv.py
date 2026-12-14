# map() transforms items; in Python 3 it returns an iterator.
from pathlib import Path
print(list(map(lambda a: a + 100, [10, 20, 30, 40, 50])))
path = Path(__file__).resolve().parent / 'emp.csv'
with path.open(encoding='utf-8') as f:
    print('Raw lines:', list(map(lambda a: a, f)))
with path.open(encoding='utf-8') as f:
    print('Split rows:', list(map(lambda a: a.strip().split(','), f)))
