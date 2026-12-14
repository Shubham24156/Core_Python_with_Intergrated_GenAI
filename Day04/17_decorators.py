# Decorators wrap a function to add behavior without rewriting it.
from functools import wraps
def decorate(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print('<h1>')
        result = function(*args, **kwargs)
        print('</h1>')
        return result
    return wrapper
def app1(): print('App1 features')
app1 = decorate(app1)
app1()
@decorate
def app2(): print('This is App2 features')
app2()
# The HTML-like tags are printed as text in the terminal.
