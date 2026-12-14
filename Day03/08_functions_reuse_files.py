# Functions avoid repeating the same file-reading code
from pathlib import Path
folder = Path(__file__).resolve().parent
def show_file(filename):
    with open(folder / filename, 'r', encoding='utf-8') as fobj:
        print(fobj.read())
# This example uses sample files included with the project.
show_file('r1.log')
print('other operation-1')
show_file('r2.log')
show_file('emp.csv')
print('Next operation-2')
print('End of the line')
