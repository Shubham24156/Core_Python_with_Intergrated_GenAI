# Nested dictionaries and list-of-dictionaries task
e1 = {'eid': [101, 102, 103], 'ename': ['Mr.A', 'Mr.B', 'Mr.C'],
      'edept': ('sales', 'prod', 'devops'),
      'eplace': {'p1': 'pune', 'p2': 'bglore', 'p3': 'hyderabad'}}
print(e1['eid'][0], e1['ename'][0], e1['edept'][0], e1['eplace']['p3'])
devices = [{'id': 'R1', 'name': 'routerA', 'config': '/etc/f1'},
           {'id': 'R2', 'name': 'routerB', 'config': '/etc/f2'},
           {'id': 'R3', 'name': 'routerC', 'config': '/etc/f3'}]
print('Q1 type:', type(devices))
print('Q2 config:', devices[1]['config'])
devices[2]['config'] = '/etc/lib/f3.cfg'
for device in devices: device['device_status'] = True
print('Q3 and Q4 updated:', devices)
d1 = {'config': ['/etc/f1', '/etc/f2', '/etc/f3']}
d2 = [{'config': '/etc/f1'}, {'config': '/etc/f2'}, {'config': '/etc/f3'}]
print(d1['config'][1], d2[1]['config'])
