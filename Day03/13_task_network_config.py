# Task 1: load key=value config, update settings, write new config
from pathlib import Path
import pprint
folder = Path(__file__).resolve().parent
source = folder / 'network.cfg'
target = folder / 'new_networks.cfg'
networks = {}
with open(source, 'r', encoding='utf-8') as fobj:
    for line in fobj:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        key, value = line.split('=', 1)
        networks[key.strip()] = value.strip()
print('Original:'); pprint.pprint(networks)
networks.update({'onboot': 'true', 'bootproto': 'static',
                 'IPADDR': '10.20.30.40', 'PREFIX': '24',
                 'DOMAIN': 'example.com', 'DNS1': '122.344.55.55',
                 'DNS2': '333.444.23.44'})
print('Updated:'); pprint.pprint(networks)
with open(target, 'w', encoding='utf-8') as wobj:
    for key, value in networks.items():
        wobj.write(f'{key}={value}\n')
print('Saved:', target.name)
# DNS values are copied exactly from the training task; they are not valid IPv4 addresses.
