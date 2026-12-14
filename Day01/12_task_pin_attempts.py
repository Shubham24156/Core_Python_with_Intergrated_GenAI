# Task: allow three PIN attempts; break on success
pin = '1234'
attempts = 0
max_attempts = 3
while attempts < max_attempts:
    entered = input('Enter a PIN number: ')
    attempts += 1
    if entered == pin:
        print(f'Success, PIN matched on attempt {attempts}')
        break
else:
    print('PIN is blocked')
# The while/else runs its else only if the loop ends without break.
