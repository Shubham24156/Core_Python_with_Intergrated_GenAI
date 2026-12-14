# Import a module or a particular member.
import os
from os import getcwd
print('os.getcwd():', os.getcwd())
print('getcwd():', getcwd())
# Avoid from os import * because names may collide.
