# Python native types: int, float, complex, bool, NoneType and collections
for value in (0, 1, -1, 12312333333333333333, 0.0, -1.3, True, False, None, 2+3j):
    print(repr(value), type(value))
print('Collections:', type('abc'), type(b'abc'), type([]), type(()), type({}), type(set()))
print(4500, '4500Rs', '4590.32$')
