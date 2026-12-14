# Access values in deeply nested lists and dictionaries
import pprint
d = {}
d['K1'] = [{'K1': ['url1', 'url2', 'url3', 'url4'], 'K2': {'K1': ['D1', 'D2']}}]
d['K2'] = 100
d['K3'] = {'K1': {'K1': {'K1': ['bash', 'ksh']}}}
pprint.pprint(d)
pprint.pprint(d['K1'])
print('Second URL:', d['K1'][0]['K1'][1])
print('Second shell:', d['K3']['K1']['K1']['K1'][1])
