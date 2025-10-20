pizza = {
    'crust': 'thick',
    'toppings': ['mushrooms', 'extra cheese'],
}

pizza_2 = {
    'crusts': ['thick', 'thin', 'stuffed'],
    'toppings': ['mushrooms', 'extra cheese'],
    'styles': ['regular']
}

#print(f"You ordered a {pizza['crust']}-crust pizza with:")
#for topping in pizza['toppings']:
#    print(f"- {topping}")

for key, value in pizza_2.items():
    if len(value) == 1:
        print(f"{key}: {value[0]}")
    else:
        print(f"{key}:")
        for item in value:
            print(f"- {item}")
