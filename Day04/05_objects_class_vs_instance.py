# Class values are shared until an object gets its own attribute.
class Box:
    bid = 101
obj1, obj2 = Box(), Box()
print('Initially:', obj1.bid, obj2.bid)
Box.bid = 505
print('Class changed:', obj1.bid, obj2.bid)
obj1.bid = 'B-123'
Box.bid = 303
print('obj1 shadows class:', obj1.bid, obj2.bid)
obj2.bid = 'B-345'
Box.bid = 404
obj3 = Box()
print('Three objects:', obj1.bid, obj2.bid, obj3.bid)
