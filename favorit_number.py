favorite_numbers = {
    'john': [5, 12, 23],
    'bob': [7, 2],
    'alice': [3, 1337],
    'mary': [9, 14, 27, 33],
    'susan': [12, 50]
}

print(favorite_numbers)
print(favorite_numbers['john'])

for name, numbers in favorite_numbers.items():
    print(f"\n{name.title()}'s favorite numbers are:")
    for number in numbers:
        print(f"- {number}")