# Variables and four output-formatting styles
pname = 'STM32'
pid = 'S1'
pcost = 5999.45
pstatus = True
print('Product name:', pname)
print('Product name: %s' % pname)
print('Product name: {}'.format(pname))
print(f'Product name: {pname}')
pname, pid, pcost, pstatus = 'Laptop', 456, 50000.34, True
print(f'''Product name is: {pname}
Product ID is: {pid}
Product cost is: {pcost}
Dispatch status: {pstatus}''')
print('''data1
data2
data3''')
