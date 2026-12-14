# Child class imports its parent from ab.py in the same folder.
import ab
class Customer(ab.Product):
    def display(self):
        print('display customer details:-')
