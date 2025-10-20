pets = {
    'dog': {'type': 'puddle', 'owner': 'Alice'},
    'cat': {'type': 'siamese', 'owner': 'Bob'},
    'parrot': {'type': 'macaw', 'owner': 'Carol'}
}

for pet, info in pets.items():
    pet_type = info['type']
    owner = info['owner']
    print(f"{pet.title()} is a {pet_type} owned by {owner}.")