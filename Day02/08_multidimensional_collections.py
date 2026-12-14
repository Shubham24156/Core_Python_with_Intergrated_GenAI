# Nested lists, list of tuples, tuple of lists, tuple of tuples
infra1 = ['Linux', 'bash', 'root', '16Gb-RAM', 'i5']
infra2 = ['OL5', 'KSH', 'userA', '8Gb-RAM', 'i3']
infra3 = ['OL6', 'TCSH', 'userB', '8Gb-RAM', 'i7']
infra = [infra1, infra2, infra3]
print('First server:', infra[0]); print('OS:', infra[0][0]); print('Shell:', infra[0][1])
print('User:', infra[0][2]); print('CPU:', infra[0][-1])
list_of_tuples = [tuple(row) for row in infra]
list_of_tuples.append(('DEB15', '/bin/bash', 'admin', '16Gb-RAM', 'i7', 'systemD'))
print('List of tuples:', list_of_tuples)
T = ([], [])
for name in ('D1', 'D2', 'D3', 'D4', 'D5'): T[0].append(name)
T[0][1] = 'Demo2'
print('Tuple of lists:', T, 'outer length:', len(T))
try: T[0] = 'Demo2'
except TypeError as exc: print('Expected immutable tuple error:', exc)
tuple_of_tuples = tuple(tuple(row) for row in infra)
print('Nested tuple value:', tuple_of_tuples[1][2])
