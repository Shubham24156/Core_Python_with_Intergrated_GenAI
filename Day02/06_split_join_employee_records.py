# split() produces a list; join() combines strings
s = '101,raj,sales,pune,1000'
print(type(s), len(s), s.split(','))
eid, ename, edept, eplace, ecost = s.split(',')
tax = int(ecost) * 0.18
print(f'Emp name: {ename}, department: {edept}, tax: {tax}, gross: {tax + int(ecost)}')
print(','.join(['Demo1', 'root', '8th Dec 2026']))
records = ('101,raj,sales,pune,1000', '102,tom,HR,bglore,2000',
           '103,leo,prod,mumbai,3000', '104,shan,sales,hyd,4000',
           '105,bibu,prod,chennai,5000')
total = 0
for record in records:
    eid, ename, edept, ecity, ecost = record.split(',')
    print(f'Emp name: {ename.title()}	City: {ecity.upper()}')
    total += int(ecost)
print('Sum of employee cost:', total)
