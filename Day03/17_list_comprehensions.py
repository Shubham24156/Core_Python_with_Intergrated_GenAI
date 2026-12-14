# Compare normal loops and list comprehensions
numbers = [10, 20, 30, 40, 50]
results = []
for number in numbers:
    results.append(number + 100)
print('Loop:', results)
print('Comprehension:', [number + 100 for number in numbers])
results = []
for number in numbers:
    if number > 30: results.append(number + 100)
    else: results.append(number + 500)
print('Conditional loop:', results)
print('Conditional comprehension:', [n + 100 if n > 30 else n + 500 for n in numbers])
