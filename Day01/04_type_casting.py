# Explicit conversions and truth values
n = 45
print(type(n), float(n), str(n))
f = 145.3256
print(int(f), str(f))
print(type(True), type(False))
for value in (0, 0.0, '', -1):
    print(repr(value), '=>', bool(value))
