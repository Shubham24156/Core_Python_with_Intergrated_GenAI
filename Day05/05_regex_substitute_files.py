import re
from pathlib import Path
s = '101,raj,sales,pune,1000'
print(re.sub('sales', 'prod', s))
print(re.sub('pune', 'Hyderabad', s))
print(re.sub('Bglore', 'Hyderabad', s))
files = ['a.html', 'demo.c', 'app.py', 'service.py', 'ab.c']
print('Python files:', [name for name in files if re.search(r'\.py$', name)])
print('Local PDF names:', [p.name for p in Path(__file__).parent.iterdir() if re.search(r'\.pdf$', p.name, re.I)])
print('Split:', re.split(r'[,;]', 'a,b;c'))
