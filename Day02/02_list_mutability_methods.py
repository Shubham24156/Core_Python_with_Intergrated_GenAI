# Strings are immutable; lists can be edited
s = 'abcd'
try: s[1] = 'x'
except TypeError as exc: print('Expected error:', exc)
try: del s[1]
except TypeError as exc: print('Expected error:', exc)
v = 'i likes python'
print(v.replace('python', 'java'), '| original:', v)
v = v.replace('python', 'java')
print('Reassigned:', v)
L = ['D1', 'D2', 140, 44.32, True, 'D3']
L[1] = 'Demo1'
del L[1]
print('After modification/deletion:', L)
removed = L.pop(0)
print('pop returns:', removed, '| remaining:', L)
L = ['Unix', 'Winx']
L.append('DEB15'); L.append('OL5'); L.insert(1, 'Qnx')
print('After append/insert:', L)
