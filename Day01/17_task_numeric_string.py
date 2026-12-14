# Task: validate a numeric string before adding 100
n = input('Enter n value: ')
if n.isdigit():
    n = int(n) + 100
    print(f'Updated n value: {n}')
else:
    print(f'Sorry given n value: {n} is not a digit')
# Note: isdigit() does not accept negative signs or decimal points.
