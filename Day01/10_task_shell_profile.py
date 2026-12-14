# Task: match a shell to its profile configuration file
shell_name = input('Enter a shell name: ')
if shell_name == 'bash':
    fname = '/etc/bashrc'
elif shell_name == 'ksh':
    fname = '/etc/kshrc'
elif shell_name == 'csh':
    fname = '/etc/cshrc'
else:
    shell_name = '/bin/nologin'
    fname = '/etc/profile'
print(f'Shell name is: {shell_name} and profile filename: {fname}')
