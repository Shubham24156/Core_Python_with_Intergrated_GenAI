# Task: log PIN attempt status without exposing PIN values.
import logging
from pathlib import Path
path = Path(__file__).resolve().parent / 'pin_history.log'
logger = logging.getLogger('day04_pin')
logger.setLevel(logging.INFO)
logger.propagate = False
if not logger.handlers:
    handler = logging.FileHandler(path, mode='a', encoding='utf-8')
    handler.setFormatter(logging.Formatter('%(levelname)s %(asctime)s %(message)s'))
    logger.addHandler(handler)
correct_pin = '1234'  # Training-only PIN, not production authentication.
for attempt in range(1, 4):
    entered = input('Enter a PIN number: ')
    if entered == correct_pin:
        logger.info('Success - PIN matched on attempt %s', attempt)
        print('Success - PIN matched -', attempt)
        break
    logger.warning('Invalid PIN - attempt %s', attempt)
    print('Invalid PIN - attempt', attempt)
else:
    print('Sorry, your PIN is blocked')
    logger.error('PIN blocked after 3 attempts')
print('History saved in', path.name)
