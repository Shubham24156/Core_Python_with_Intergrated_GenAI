# JSON: dumps Python to JSON text; loads JSON text to Python
import json
d = {'K1': ('D1', 'D2', 'D3'), 'K2': [10, 20, 30],
     'K3': {'K1': 'V1', 'K2': 'V2'}, 'active': True, 'missing': None}
js = json.dumps(d)
print('JSON:', js)
restored = json.loads(js)
print('Python:', restored)
print('Tuple became list:', type(restored['K1']))
print('Pretty JSON:\n', json.dumps(d, indent=2))
# JSON uses null for Python None, and true/false for Python booleans.
