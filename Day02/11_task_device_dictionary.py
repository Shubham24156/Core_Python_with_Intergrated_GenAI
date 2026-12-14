# Task: collect five unique device IDs and names
devices = {}
print('No. of devices:', len(devices))
while len(devices) < 5:
    device_id = input('Enter a device ID: ').strip()
    if not device_id:
        print('Device ID cannot be empty'); continue
    if device_id in devices:
        print(f'Sorry, device ID {device_id} already exists'); continue
    devices[device_id] = input('Enter a device name: ')
print('No. of devices:', len(devices))
for device_id, name in devices.items(): print(f'{device_id} - {name}')
