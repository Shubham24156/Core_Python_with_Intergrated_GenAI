# Assertions check assumptions, but are not a replacement for input validation.
assert 10 == 10
port = 5000
assert port > 3000
try:
    assert port < 3000, 'Expected demonstration: port is not below 3000'
except AssertionError as error:
    print('Caught AssertionError:', error)
