favorite_places = {
    'bob': ['paris', 'london', 'new york'],
    'john': ['tokyo', 'seoul'],
    'will': [],
    'ben': ['sydney'],
}

for key, val in favorite_places.items():
    if len(val) == 0:
        print(f"{key.title()} has no favorite places listed.")
    elif len(val) == 1:
        print(f"{key.title()}'s favorite place is {val[0].title()}.")
    else:
        print(f"{key.title()}'s favorite places are:")
        for place in val:
            print(f"- {place.title()}")