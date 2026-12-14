# Standard library: os and sys; portable OS information
import os
import sys
import platform
print('sys.platform:', sys.platform)
print('os.name:', os.name)
print('Platform:', platform.platform())
if sys.platform.startswith('linux'):
    print('uname -a exit code:', os.system('uname -a'))
    with os.popen('uname -a') as stream:
        print('uname output:', stream.read().strip())
else:
    print('uname -a is a Unix/Linux command; skipped on this system.')
