# Same network automation task divided into reusable functions
from pathlib import Path
folder = Path(__file__).resolve().parent
def create_empty():
    """Create an empty dictionary."""
    return {}
def load_config(networks, filename):
    """Read key=value lines into the dictionary."""
    with open(folder / filename, 'r', encoding='utf-8') as fobj:
        for line in fobj:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            key, value = line.split('=', 1)
            networks[key.strip()] = value.strip()
    return networks
def display(networks):
    """Display network settings."""
    for key, value in networks.items():
        print(f'{key} - {value}')
def update_network(networks):
    """Convert example dynamic settings to static settings."""
    networks.update({'onboot': 'true', 'bootproto': 'static',
                     'IPADDR': '10.20.30.40', 'PREFIX': '24',
                     'DOMAIN': 'example.com', 'DNS1': '122.344.55.55',
                     'DNS2': '333.444.23.44'})
    return networks
def save_config(networks, filename):
    """Write settings to a new configuration file."""
    with open(folder / filename, 'w', encoding='utf-8') as wobj:
        for key, value in networks.items():
            wobj.write(f'{key}={value}\n')
def main():
    networks = load_config(create_empty(), 'network.cfg')
    print('Original settings:'); display(networks)
    update_network(networks)
    print('\nUpdated settings:'); display(networks)
    save_config(networks, 'new_networks.cfg')
    print('Saved new_networks.cfg')
if __name__ == '__main__':
    main()
