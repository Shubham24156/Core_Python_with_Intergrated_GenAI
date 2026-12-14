# Write application information to a new file using mode w
from pathlib import Path
app, version, port, debug_mode = 'flask-CRM', 1.0, 5001, True
path = Path(__file__).resolve().parent / 'r1.log'
with open(path, 'w', encoding='utf-8') as wobj:
    wobj.write('Data-1\n')
    wobj.write(f'App {app} version is:{version}\n')
    wobj.write(f'{app} running port number:{port}\n')
    wobj.write(f'{app} mode is {debug_mode}\n')
    wobj.write('-' * 25 + '\n')
print('Wrote:', path.name)
# w overwrites an existing file; a appends instead.
