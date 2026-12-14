# print() returns None; None is falsy
result = print('Hello')
print('print() returned None:', result is None)
print(type(None))
if print('Hello'):
    print('Yes')
else:
    print('No')
