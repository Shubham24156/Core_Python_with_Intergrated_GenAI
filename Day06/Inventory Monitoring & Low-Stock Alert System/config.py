import os

# Dynamically calculate base directory relative to this config file's location
# This allows it to run smoothly on any OS (Windows, macOS, Linux, or Colab)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
SRC_DIR = os.path.join(BASE_DIR, 'src')
LOGS_DIR = os.path.join(BASE_DIR, 'logs')
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')

DEFAULT_INVENTORY_PATH = os.path.join(DATA_DIR, 'inventory.csv')
EXAMPLE_INVENTORY_PATH = os.path.join(DATA_DIR, 'inventory.example.csv')
LOG_FILE_PATH = os.path.join(LOGS_DIR, 'inventory.log')
