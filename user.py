user_0 = {  'username': 'efermi',  'first': 'enrico',  'last': 'fermi',} 

for key, value in user_0.items():     
    print(f"Key: {key}")     
    print(f"Value: {value}\n")

print("-----")

for x in user_0.items():     
    print(f"X: {x}")

print("-----")

for only_keys in user_0.keys():     
    print(f"only_keys: {only_keys}")

print("-----")

for only_values in user_0.values():     
    print(f"only_values: {only_values}")