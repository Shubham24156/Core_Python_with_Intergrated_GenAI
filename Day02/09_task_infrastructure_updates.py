# Task: update OL5 RAM, add OL6 SSD, add DEB15 server
infra = [['Linux', 'bash', 'root', '16Gb-RAM', 'i5'],
         ['OL5', 'KSH', 'userA', '8Gb-RAM', 'i3'],
         ['OL6', 'TCSH', 'userB', '8Gb-RAM', 'i7']]
infra[1][3] = '16Gb-RAM'
infra[2].append('550GB SSD')
infra.append(['DEB15', '/bin/bash', 'admin', '16Gb-RAM', 'i7', 'systemD'])
for server in infra: print(server)
print('Number of servers:', len(infra))
