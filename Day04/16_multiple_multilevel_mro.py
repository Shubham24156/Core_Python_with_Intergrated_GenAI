# Multiple inheritance, multilevel inheritance and MRO.
class Pa: pass
class Pb: pass
class C1(Pa, Pb): pass
print('Multiple inheritance:', C1.__mro__)
class Parent: pass
class Child(Parent): pass
class Grandchild(Child): pass
print('Multilevel inheritance:', Grandchild.__mro__)
print('All new-style classes inherit object:', object in Grandchild.__mro__)
