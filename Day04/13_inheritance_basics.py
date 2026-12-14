# Single inheritance and attribute overriding.
class Product:
    pname = 'pX'
    pid = 'P123'
class Customer(Product):
    cname = 'cusA'
    pid = 45
    parent_pid = Product.pid
obj = Customer()
print(obj.pname, obj.cname, obj.pid, obj.parent_pid)
