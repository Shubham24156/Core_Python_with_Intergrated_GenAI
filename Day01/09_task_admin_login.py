# Task: only root/admin may select an application port
login_name = input('Enter a login name: ')
if login_name == 'root' or login_name == 'admin':
    port_text = input('Enter a port number: ')
    try:
        port = int(port_text)
        app = 'CRM' if 5001 <= port <= 5999 else 'demoApp'
        print(f'App name is: {app} running port number: {port}')
    except ValueError:
        print('Please enter a valid integer port number.')
else:
    print('Sorry, you are not admin')
