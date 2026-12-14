# Global scope, local variables and return values
def set_app():
    global app, port
    app = 'fastApi'
    port = 8000
def show_app():
    print(f'App name {app} port:{port}')
def show_port():
    print(f'running port number:{port}')
set_app(); show_app(); show_port()
def get_app():
    my_app = 'Flask-CRM'
    return my_app
print('Returned:', get_app())
try:
    print(my_app)
except NameError as exc:
    print('Expected local-scope error:', exc)
def no_return():
    value = 10
print('Implicit return:', no_return())
def two_values():
    return 'D1', 'D2'
print('Tuple return:', two_values())
def add_if_over_50(value):
    if value > 50:
        return value + 100
results = [add_if_over_50(x) for x in [51, 52, 53, 10, 20, 30]]
print('Last three:', results[-3:], 'All:', results)
