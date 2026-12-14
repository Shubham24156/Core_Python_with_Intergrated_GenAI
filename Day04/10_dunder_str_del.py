# __str__ must return a string; __del__ timing is not guaranteed.
class Box:
    def __init__(self, value): self.value = value
    def __str__(self): return str(self.value)
print(str(Box('Hello')))
print(str(Box(45)))
class Greeting:
    def __init__(self): print('Welcome')
    def __del__(self): print('Thank you (cleanup timing varies)')
obj = Greeting()
del obj
# Do not call del(self) inside __del__; prefer context managers for cleanup.
