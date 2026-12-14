# Built-in types are also classes.
for value in (int(), int(15), str('Hello'), list(), tuple(), dict(), set()):
    print(repr(value), type(value))
