# ^ beginning, $ end, . any character, [] character class, | alternatives.
import re
text = '101,raj,sales,pune'
for pattern in (r'^sales', r'^l', r'sales$', r'prod|sales|devops'):
    print(pattern, bool(re.search(pattern, text)))
print(re.search(r'^l', 'list of sales emps'))
print(re.search(r'sales$', 'this ends with sales'))
print(re.findall(r'....$', 'langchain is a genai development framework'))
print(re.findall(r'...dev...', 'langchain is a genai development framework'))
print(re.findall(r'dev.*', 'langchain is a genai development framework'))
print('Starts letter, ends digit:', bool(re.fullmatch(r'[A-Za-z].*[0-9]', 'A-123')))
print('Arun/arun:', bool(re.fullmatch(r'[Aa]run', 'Arun')))
print('Digits:', re.findall(r'\d+', 'port 5000 and 6000'))
print('Whitespace:', bool(re.search(r'\s', 'hello world')))
# In Python re, \w also matches underscore (and Unicode word characters).
