users = {
    'bob b': {
        'first_name': 'bob',
        'last_name': 'brown',
        'location': 'stockholm',
    },
    'john s': {
        'first_name': 'john',
        'last_name': 'smith',
        'location': 'gothenburg',
    },
    'will s': {
        'first_name': 'will',
        'last_name': 'sanders',
        'location': 'malmo',
    }
}

for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first_name']} {user_info['last_name']}"
    location = user_info['location']
    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")