# Cross-module inheritance: ab.py -> demo1.py -> this script.
import demo1
obj = demo1.Customer()
obj.display()
