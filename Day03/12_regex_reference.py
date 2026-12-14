# Inspect built-in regular-expression functions and try examples
import re
print('search:', re.search(r'\d+', 'port 5001').group())
print('sub:', re.sub(r'\d+', 'XXXX', 'port 5001'))
# For full documentation in an interactive terminal: help(re.search), help(re.sub)
