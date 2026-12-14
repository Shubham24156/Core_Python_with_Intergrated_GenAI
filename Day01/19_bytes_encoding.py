# bytes are immutable; indexing returns integer byte values
value = b'Abc'
print(type(value), value[0], value[-1])
for byte in value:
    print(byte)
print(value.decode('utf-8'))
msg = 'This is test message device-A'
print(type(msg), len(msg))
transmit = msg.encode('utf-8')
print(transmit)
final_msg = transmit.decode('utf-8')
print(final_msg)
