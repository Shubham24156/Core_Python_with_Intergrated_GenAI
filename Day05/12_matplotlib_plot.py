# Optional external package: python -m pip install matplotlib
from pathlib import Path
try:
    import matplotlib
    matplotlib.use('Agg')  # save a chart without needing a GUI window
    import matplotlib.pyplot as plt
except ImportError:
    print('Install matplotlib: python -m pip install matplotlib')
else:
    plt.plot([1, 2, 3], [10, 5, 15])
    path = Path(__file__).resolve().parent / 'example_plot.png'
    plt.savefig(path)
    plt.close()
    print('Saved:', path.name)
