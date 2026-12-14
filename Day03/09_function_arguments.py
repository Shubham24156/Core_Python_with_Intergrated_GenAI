# Required, default, positional and keyword arguments
def required(a1, a2):
    print('a1=', a1, 'a2=', a2)
required(100, 200)
required('Data1', True)
required([], [])
def defaults(a1=True, a2=100):
    print('a1=', a1, 'a2=', a2)
defaults()
defaults(450)
defaults(15, 25)
defaults(a2=900)
def mixed(a1, a2, a3, a4=True, a5='data'):
    print(a1, a2, a3, a4, a5)
mixed(10, 20, 30)
# A required parameter cannot follow a default parameter.
# Wrong: def f(a=1, b): ...  (SyntaxError)
