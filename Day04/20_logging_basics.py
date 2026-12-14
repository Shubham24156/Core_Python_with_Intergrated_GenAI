# Log messages to app.log; use a named logger with a dedicated handler.
import logging
from pathlib import Path
path = Path(__file__).resolve().parent / 'app.log'
logger = logging.getLogger('day04_app')
logger.setLevel(logging.INFO)
logger.propagate = False
if not logger.handlers:
    handler = logging.FileHandler(path, encoding='utf-8')
    handler.setFormatter(logging.Formatter('%(levelname)s %(asctime)s %(message)s'))
    logger.addHandler(handler)
logger.info('Operation is done')
logger.info('Demo1')
print('Wrote', path.name)
