# A function can construct and return an object of a nested class.
def connect(args):
    class Connection:
        def __init__(self, args): self.args = args
        def method1(self): return 'Query-1'
        def method2(self): return self.args, 'STDOUT'
    return Connection(args)
obj = connect('connection-dsn')
print(obj.method1())
print(obj.method2())
