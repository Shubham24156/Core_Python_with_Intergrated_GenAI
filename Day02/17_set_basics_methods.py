# Sets: unordered, unique, no index; empty set is set()
print('Empty braces:', type({}), 'empty set:', type(set()))
s = {'K1', 'K2', 10, 20, 10, 20, 'K1', 'V1'}
print(type(s), len(s), s)
L = ['data1', 'data2', 'data2', 'data2', 'data3', 'data3']
print('Original count:', len(L), 'unique:', set(L))
print('List of unique values (order not guaranteed):', list(set(L)))
s = {'D1', 'D2'}
s.add('D3'); s.update(['D4', 'D5', 'D3'])
print('After add/update:', s)
s = {'D1', 10, 20, 30, 40, 50}
s.remove(10); s.discard(30)
print('Popped arbitrary element:', s.pop())
print('Remaining:', s)
# remove(missing) raises KeyError; discard(missing) does not.
