# try / except / else / finally and common runtime errors.
print('Test-1', 'Test-2', 'Test-3')
var = 120
try:
    print(VAR)
except NameError as exc:
    print('Expected error:', exc)
else:
    print(var + 100)
finally:
    print('Var value is:', var)
print('Test-4', 'Test-5')
from pathlib import Path
try:
    with (Path(__file__).resolve().parent / 'invalidFile').open() as f:
        for line in f: print(line)
except FileNotFoundError as exc:
    print('Expected missing-file error:', exc)
print('End of the line')
