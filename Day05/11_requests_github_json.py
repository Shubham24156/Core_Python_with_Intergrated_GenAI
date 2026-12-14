# API returns a list of organization dictionaries (when available).
try:
    import requests
except ImportError:
    print('Install requests: python -m pip install requests')
else:
    try:
        response = requests.get('https://api.github.com/users/hadley/orgs', timeout=10)
        response.raise_for_status()
        print('Status:', response.status_code, 'Content-Type:', response.headers.get('Content-Type'))
        data = response.json()
        print('Data type:', type(data), 'Count:', len(data))
        if isinstance(data, list):
            for item in data:
                print(item.get('login'))
    except (requests.RequestException, ValueError) as error:
        print('API request/JSON failed:', error)
