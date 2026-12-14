# Optional external package: python -m pip install requests
from pathlib import Path
try:
    import requests
except ImportError:
    print('Install requests: python -m pip install requests')
else:
    try:
        response = requests.get('https://www.google.com', timeout=10)
        response.raise_for_status()
        print('Status:', response.status_code)
        print('Content-Type:', response.headers.get('Content-Type'))
        html = response.text
        print('HTML length:', len(html))
        target = Path(__file__).resolve().parent / 'test.html'
        target.write_text(html, encoding='utf-8')
        print('Saved:', target.name)
    except requests.RequestException as error:
        print('Network request failed:', error)
