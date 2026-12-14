# Lists: ordered, indexed, mutable, mixed types
prod_info = ['Laptop', 59999.45, 123, True]
print(type(prod_info), len(prod_info))
print(prod_info[0], prod_info[-1], prod_info[-2:])
for item in prod_info: print(item)
for char in 'hello': print('TestMessage', char)
for word in ['hello']: print('DevMessage:', word)
print('e' in 'hello')
print('index.html' in ['p1.c', 'p2.java', 'demo1.py', 'index.html', 'r1.log'])
