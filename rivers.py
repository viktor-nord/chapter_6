rivers = {'nile': 'egypt', 'amazon': 'brazil', 'yangtze': 'china'}

for key, value in rivers.items():
    print(f"The {key.title()} runs through {value.title()}.")

for val in rivers:
    print(f"{val.title()}")

for val in rivers.values():
    print(f"{val.title()}")