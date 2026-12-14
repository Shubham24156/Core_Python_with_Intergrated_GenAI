# Arithmetic, assignment, string, comparison, logical, membership
print(10 + 20, 10 + 20.0)
n = 1
n += 1
print('Incremented:', n)
print('Hello' + 'Python', 'Python' + str(3.15) + 'Version')
s1, s2 = '40', '60'
print(s1 + s2, int(s1) + int(s2), s1 + 'Rs')
print(type(int(s1) + float(s2)))
print(98.45 > 90, 'root' == 'root', 'root' == 'Root')
port = 5000
print(port > 3000 and port < 6000)
port = 8000
print(port > 3000 and port < 6000)
server_name = 'Linux'
print(server_name == 'Linux' or server_name == 'winx')
print(not True, not False)
s = '101,raj,sales,pune,1000'
print('sales' in s, 'prod' in s)
