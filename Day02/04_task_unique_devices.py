# Task: collect five UNIQUE device names; skip duplicates
devices = []
print('No. of devices:', len(devices))
while len(devices) < 5:
    name = input('Enter a device name: ').strip()
    if not name:
        print('Device name cannot be empty')
        continue
    if name in devices:
        print(f'Sorry, the device {name} already exists')
        continue
    devices.append(name)
print('No. of devices:', len(devices))
for device in devices: print(device)
