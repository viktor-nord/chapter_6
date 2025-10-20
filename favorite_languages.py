favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

my_set = {'cpython', 'ajava', 'pc++', 'ajava'}
print(my_set)

friends = ['phil', 'sarah']

print(favorite_languages)
print(favorite_languages['sarah'])

for name, language in favorite_languages.items():
    if name in friends:
        print(f"Hi {name.title()}, I see your favorite language is {language.title()}!")
    else:
        print(f"{name.title()}'s favorite language is {language.title()}.")

if 'erin' not in favorite_languages.keys():
    print("Erin, please take our poll!")

for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thank you for taking the poll.")

for lang in favorite_languages.values():
    print(f"The following languages have been mentioned: {lang.title()}.")

for lang in set(favorite_languages.values()):
    print(f"SET: The following languages have been mentioned: {lang.title()}.")

print('------')

new_people = ['jen', 'bob', 'john', 'phil', 'mike', 'anna']

for person in new_people:
    if person in favorite_languages.keys():
        print(f"Thank you for taking the poll, {person.title()}.")
    else:
        print(f"{person.title()}, please take our poll!")

print('------')

print(favorite_languages.keys())