# Tuples: ordered, indexed, immutable
print(type([]), type(()))
device_info = ('STM32', '12V', 4590.32, True)
print(type(device_info), len(device_info))
print(device_info[0], device_info[-1], device_info[-2:])
for item in device_info: print(item)
print(type(()), type((10)), type((10,)), type((10, 20)))
v1, v2, v3 = 100, 'demo1', '4KB'
print(v1, v2, v3)
emp_info = ['Raj', 'sales', 'pune', 1000]
ename, edept, eplace, ecost = emp_info
print(ename, edept, eplace, ecost)
