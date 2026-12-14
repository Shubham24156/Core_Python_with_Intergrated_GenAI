# Raise ValueError when the entered login is not root.
try:
    login_name = input('Enter a login name: ')
    if login_name != 'root':
        raise ValueError('Sorry, you are not a root user')
except ValueError as exc:
    print(exc)
else:
    print('Login is Success')
