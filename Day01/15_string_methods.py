# Built-in string methods; methods return new strings
s = 'python'
print(s.upper(), s)  # original string unchanged
print('ABC'.lower(), 'ABC'.title(), 'ABC'.isupper())
s1, s2 = '45', 'abc'
print(type(s1), type(s2), int(s1) + 100)
try:
    print(int(s2))
except ValueError as error:
    print('Expected ValueError:', error)
print(s1.isdigit(), s2.isdigit())
for text in ('data', 'data\n', 'data\t', 'data ', 'data:'):
    print(repr(text), '=>', repr(text.strip()))
print('Remove colon:', 'data:'.strip(':'))
print('Count:', 'gemma2b'.count('gemma2b'), 'gemma2b'.count('xyz'))
text = 'data\n'
text = text.strip()
print('Updated text:', repr(text))
# Explore in Python shell: help(str.isdigit), help(str.strip)
