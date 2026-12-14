# String indexes are 0-based; strings are immutable
s = 'python'
print(s[0], s[3], s[5])
try:
    print(s[6])
except IndexError as error:
    print('Expected IndexError:', error)
print(s[1:4], s[1:], s[:1])
print(s[-1], len(s), s[-2], s[-2:], s[-3:])
