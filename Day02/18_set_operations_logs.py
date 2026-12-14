# Compare two lists of log/service names using set operations
log1 = ['systemd', 'init', 'apache2', 'httpd']
log2 = ['init', 'apache2', 'prometheus', 'winutils']
s1, s2 = set(log1), set(log2)
print('Union:', s1 | s2, s1.union(s2))
print('Intersection:', s1 & s2, s1.intersection(s2))
print('Symmetric difference:', s1 ^ s2, s1.symmetric_difference(s2))
print('Only in log1:', s1 - s2, s1.difference(s2))
print('Only in log2:', s2 - s1, s2.difference(s1))
# Set display order can change between runs.
