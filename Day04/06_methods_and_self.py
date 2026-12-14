# obj.method(x) passes obj automatically as the first argument (self).
def hello(): print('Hello')
hello()
class Box:
    def f1(self):
        print('self:', self)
obj1 = Box()
print('obj1:', obj1)
obj1.f1()
obj2 = Box()
print('obj2:', obj2)
obj2.f1()
class Product:
    pcost = 100.0
    def update_cost(self, pc):
        print('B:', self.pcost)
        self.pcost = pc
item = Product()
print('A:', item.pcost)
item.update_cost(500)
print('C:', item.pcost)
