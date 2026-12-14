# Optional internet task: fetch public GitHub organizations via requests
# Install first: python -m pip install requests
try:
    import requests
except ImportError:
    print('requests is not installed. Run: python -m pip install requests')
else:
    try:
        response = requests.get('https://api.github.com/users/hadley/orgs', timeout=10)
        response.raise_for_status()
        print('Content-Type:', response.headers.get('Content-Type'))
        pd_data = response.json()
        print('Result type:', type(pd_data), 'number of orgs:', len(pd_data))
        if pd_data:
            print('First item type:', type(pd_data[0]))
            print('First login:', pd_data[0].get('login'))
        else:
            print('No organizations returned')
    except requests.RequestException as exc:
        print('Network/API request failed:', exc)
# Internet access and public API availability are required.
