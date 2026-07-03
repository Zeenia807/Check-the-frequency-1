test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

print("The test dictionary is:", test_dict)

search_value = int(input("Enter the value to check its frequency: "))

frequency = 0
for value in test_dict.values():
    if value == search_value:
        frequency += 1

print(f"The frequency of value {search_value} is: {frequency}")