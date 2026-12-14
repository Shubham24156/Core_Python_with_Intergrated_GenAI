# if, if/else and truthy/falsy values
if True:
    print('This is Trueblock-1')
    print('This is Trueblock-2')
    print('This is Trueblock-3')
print('Next Section')
for value in ('', 'kk', None):
    if value:
        print(repr(value), '=> Yes')
    else:
        print(repr(value), '=> No')
n = input('Enter n value (blank is allowed): ')
if n:
    print(f'n value is: {n}')
else:
    print('Sorry your input is missing')
