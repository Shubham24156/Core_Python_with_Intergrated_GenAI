# sort() and keyword arguments; print end= controls line endings
items = ['csh', 'tcsh', 'ash', 'psh', 'bash']
items.sort()
print('Ascending:', items)
items.sort(reverse=True)
print('Descending:', items)
for item in ['D1', 'D2', 'D3']:
    print(item)
for item in ['D1', 'D2', 'D3']:
    print(item, end=' ')
print()
