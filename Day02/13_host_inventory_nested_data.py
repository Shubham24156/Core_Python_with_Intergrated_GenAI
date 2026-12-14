# Host inventory: list of dicts, dict of lists, dict of dicts
import pprint
hosts = [{'os': 'RHL5', 'config': 'vm.cfg', 'IP': '10.20.30.40', 'port': 9091},
         {'os': 'RHL6', 'config': 'vm.cfg', 'IP': '10.20.30.50', 'port': 9092},
         {'os': 'RHL9', 'config': 'vm.cfg', 'IP': '10.20.30.60', 'port': 9093}]
hosts.append({'os': 'OL8', 'config': 'vm.cfg', 'IP': '10.20.33.33', 'port': 5051})
pprint.pprint(hosts)
# A dict of lists should have aligned list lengths for row-wise records.
host_columns = {'os': ['RHL5', 'RHL6', 'RHL9'],
                'config': ['vm.cfg'] * 3,
                'IP': ['10.20.30.40', '10.20.30.50', '10.20.30.60'],
                'port': [9091, 9092, 9093]}
pprint.pprint(host_columns)
host_map = {}
for number, host in enumerate(hosts[:3], start=1): host_map[f'VM{number}'] = host
pprint.pprint(host_map)
