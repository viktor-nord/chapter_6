person_1 = {'first_name': 'john', 'last_name': 'smith', 'age': 10, 'city': 'stockholm'}
person_2 = {'first_name': 'bob', 'last_name': 'burger', 'age': 20, 'city': 'gothenburg'}
person_3 = {'first_name': 'jen', 'last_name': 'jenson', 'age': 30, 'city': 'new york'}

people = {
    'person_1': person_1,
    'person_2': person_2,
    'person_3': person_3,
}

for data in people.values():
    full_name = f"{data['first_name']} {data['last_name']}"
    location = data['city']
    print(f"\tFull name: {full_name.title()}")
    print(f"\tcity: {location.title()}")
    print(f"\tAge: {data['age']}\n")