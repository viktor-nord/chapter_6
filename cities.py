cities = {
    'paris': {
        'country': 'france', 
        'population': 2148000, 
        'fact': 'known as the city of light', 
        'eu_member': 'yes'
    },
    'tokyo': {
        'country': 'japan', 
        'population': 13960000, 
        'fact': 'has the busiest pedestrian crossing in the world', 
        'eu_member': 'no'
    },
    'new york': {
        'country': 'usa', 
        'population': 8419000, 
        'fact': 'home to the statue of liberty', 
        'eu_member': 'no'
    },
}

for city, info in cities.items():
    country = info['country']
    population = info['population']
    fact = info['fact']
    print(f"{city.title()} is in {country.title()}.")
    print(f"\tPopulation: {population}")
    print(f"\tFact: {fact}")
    print(f"\tEU Member: {info['eu_member'].title()}\n")