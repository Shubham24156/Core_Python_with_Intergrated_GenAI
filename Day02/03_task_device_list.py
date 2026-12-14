# Task: collect five device names in a list (duplicates allowed)
devices = []
print('No. of devices:', len(devices))
count = 0
while count < 5:
    devices.append(input('Enter a device name: '))
    count += 1
print('No. of devices:', len(devices))
for device in devices: print(device)
