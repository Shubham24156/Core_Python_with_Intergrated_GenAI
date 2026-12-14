# Task: collect and display product details interactively
pname = input('Enter a Product Name: ')
pid = input(f'Enter {pname} ID: ')
pcost = input(f'Enter {pname} Cost: ')
pstatus = input('Enter dispatch status: ')
print(f'''Product name is: {pname}
Product ID is: {pid}
Product cost is: {pcost}
Dispatch status: {pstatus}''')
# input() always returns str until explicitly converted.
