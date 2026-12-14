# Task: convert tuple to list to change its contents
config_files = ('/etc/f1', '/etc/f2', '/etc/f3', '/etc/f4')
editable = list(config_files)
removed = editable.pop(1)  # remove index 1 (/etc/f2)
editable.append(r'C:\win321.cfg')  # raw string preserves backslashes
editable[0] = '/etc/hosts'  # modify original index 0
config_files = tuple(editable)
print('Removed:', removed)
print('Updated tuple:', config_files)
