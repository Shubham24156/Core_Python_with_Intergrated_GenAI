# Optional dependency: python -m pip install pandas
from pathlib import Path
try:
    import pandas as pd
except ImportError:
    print('Install pandas first: python -m pip install pandas')
else:
    df = pd.read_csv(Path(__file__).resolve().parent / 'emp.csv')
    print('All rows:\n', df)
    print('Name and city:\n', df[['ename', 'ecity']])
    print('Rows 1 through 5 (inclusive):\n', df.loc[1:5])
    print('Selected columns and rows:\n', df.loc[1:5, ['ename', 'ecity']])
