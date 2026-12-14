# Task: validate an LLM model name
model = input('Enter an LLM model name: ')
if len(model) == 0:
    print('Sorry you have not entered anything')
else:
    print(f'Input model name is: {model}')
# Equivalent truthiness check:
if model:
    print(f'Input model name is: {model}')
else:
    print('Sorry you have not entered anything')
