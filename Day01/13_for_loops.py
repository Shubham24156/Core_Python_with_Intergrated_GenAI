# for loop, break, continue, and summing digits
for char in 'python':
    print('var value:', char)
    print('------------------')
for char in 'Ab':
    print('var value:', char)
for char in 'abcdef':
    if char == 'c':
        break
    print('Before break:', char)
for char in 'abcdef':
    if char == 'c':
        continue
    print('After skipping c:', char)
s = '123456789'
total = 0
for char in s:
    total += int(char)
else:
    print(f'Sum of {s} is {total}')
