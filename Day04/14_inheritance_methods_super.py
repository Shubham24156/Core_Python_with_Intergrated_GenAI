# Child classes inherit and override parent methods.
class Product:
    def display(self): print('display product details:-')
class Customer(Product):
    def report(self): print('Customer report')
    def display(self):
        print('display customer details:-')
        super().display()
obj = Customer()
obj.display(); obj.report()
class ProductWithInit:
    def __init__(self): print('Parent constructor ran')
class CustomerWithInit(ProductWithInit):
    def display(self): print('Customer details')
customer = CustomerWithInit()
customer.display()
