# __dict__ shows attributes; __call__ makes an instance callable.
class Product:
    pid = 101
    pname = 'Laptop'
    def f1(self): pass
print('Class attributes:', list(Product.__dict__.keys()))
class PlainBox:
    def __init__(self): self.a = 'Hello'
plain = PlainBox()
print('PlainBox callable?', callable(plain))
try: plain()
except TypeError as e: print('Expected TypeError:', e)
def f1(): print('Hi')
print('Function callable?', callable(f1))
f1(); f1.__call__()
class CallableBox:
    def __init__(self): self.a = 'Hello'
    def __call__(self): return self.a
obj = CallableBox()
print('CallableBox callable?', callable(obj), 'result:', obj())
# In some AI frameworks, a chain object can be callable too.
