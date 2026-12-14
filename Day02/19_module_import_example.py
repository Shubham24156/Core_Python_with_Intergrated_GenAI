# Import ab.py from the same directory
import ab
import sys
print('Imported app:', ab.app)
print('Imported port:', ab.port)
print('Module file:', ab.__file__)
print('First module search path:', sys.path[0])
# Python may create __pycache__ when importing a local module.
