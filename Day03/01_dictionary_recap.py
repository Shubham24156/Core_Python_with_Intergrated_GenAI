# Dictionary recap: exact keys, get, setdefault, keys, values, items
d = {'K1': 'V1', 'K2': 'V2'}
print(d['K1'])
try:
    print(d['k1'])
except KeyError as exc:
    print('Expected KeyError (case matters):', exc)
print(d.get('K1'), d.get('k1'))
d.setdefault('K3', 'V3')
print(d)
for key in d:
    print(key, end=' ')
print('\nKeys:', list(d.keys()))
print('Values:', list(d.values()))
print('Items:', list(d.items()))
