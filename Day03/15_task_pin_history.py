# Task 2: track PIN attempts, status and timestamps in append-only log
from datetime import datetime
from pathlib import Path
log_path = Path(__file__).resolve().parent / 'pin_history.log'
correct_pin = '1234'
max_attempts = 3
with open(log_path, 'a', encoding='utf-8') as log:
    for attempt in range(1, max_attempts + 1):
        entered = input('Enter a PIN number: ')
        timestamp = datetime.now().astimezone().isoformat(timespec='seconds')
        if entered == correct_pin:
            log.write(f'{timestamp} | attempt={attempt} | validpin\n')
            print(f'Success PIN matched on attempt {attempt}')
            break
        log.write(f'{timestamp} | attempt={attempt} | invalidpin\n')
        print(f'Invalid PIN (attempt {attempt}/{max_attempts})')
    else:
        timestamp = datetime.now().astimezone().isoformat(timespec='seconds')
        log.write(f'{timestamp} | attempt={max_attempts} | pinblocked\n')
        print('PIN is blocked')
print('Attempt history appended to:', log_path.name)
# Never log actual PIN values; this exercise uses a hardcoded demo PIN only.
