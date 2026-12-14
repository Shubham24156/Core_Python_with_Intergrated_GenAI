# Task: CRM for ports 5001-5999, otherwise demoApp
port_text = input('Enter a port number: ')
try:
    port = int(port_text)
    app = 'CRM' if 5001 <= port <= 5999 else 'demoApp'
    print(f'App name is: {app} running port number: {port}')
except ValueError:
    print('Please enter a valid integer port number.')
