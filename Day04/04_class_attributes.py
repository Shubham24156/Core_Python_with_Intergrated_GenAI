# Classes are types; class attributes are case-sensitive and editable.
class Product:
    pid = 101
    pcost = 990.32
    pstatus = True
print(type(Product), type(int), type(list))
print(Product.pid, Product.pcost, Product.pstatus)
try: print(Product.Pid)
except AttributeError as e: print('Expected AttributeError:', e)
try: print(Pid)
except NameError as e: print('Expected NameError:', e)
Product.pid = 505
Product.vendor = 'cisco'
print(Product.pid, Product.vendor)
del Product.pid
class Box:
    box_id = 105
print(Box.box_id)
Box.box_id = 505
Box.box_id = 'B123'
print(Box.box_id)
