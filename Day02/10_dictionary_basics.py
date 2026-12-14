# Dictionaries: unique keys, mutable values, key-based access
emp = {'eid': 123, 'ename': 'Raj', 'edept': 'sales'}
print(type(emp), len(emp), emp['eid'])
try: print(emp['Eid'])
except KeyError as exc: print('Expected case-sensitive key error:', exc)
for key in emp: print('Key:', key)
for key in emp: print('Value:', emp[key])
for key in emp: print(f'{key} - {emp[key]}')
d = {'K1': 100, 'K2': 1.44, 'K3': 'demoA', 'K4': True}
d['K2'] = '/etc/networks'
d['K2'] = '/var/log/r1.log'
d['K5'] = '10.20.30.40'
print('Removed:', d.pop('K3'))
print(d, 'K1 exists:', 'K1' in d, 'K3 exists:', 'K3' in d)
