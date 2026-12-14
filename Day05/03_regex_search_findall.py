import re
text = '101,raj,sales,pune'
print(re.search('sales', text))
print(re.search('prod', text))
print('Match?', bool(re.search('sales', text)))
print('Case sensitive:', re.search('SALES', text))
print('Ignore case:', re.search('SALES', text, re.I))
print('First:', re.search('sales', 'sales,sales,sales'))
print('All:', re.findall('sales', 'sales,sales,sales'))
