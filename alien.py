alien_0 = {'color': 'green', 'points': 5,}
alien_1 = {'color': 'red', 'points': 15,}
alien_2 = {'color': 'yellow', 'points': 50,}

aliens = [alien_0, alien_1, alien_2]

print(aliens)

aliens_2 = [
    {'color': 'green', 'points': 5,},
    {'color': 'red', 'points': 15,},
    {'color': 'yellow', 'points': 50,}
]

print(aliens_2)

aliens_3 = []
for alien_number in range(10):
    if alien_number < 3:
        new_alien = {'color': 'green', 'points': 5, 'speed': 'slow',}
    elif alien_number < 6:
        new_alien = {'color': 'yellow', 'points': 10, 'speed': 'medium',}
    else:
        new_alien = {'color': 'red', 'points': 15, 'speed': 'fast',},
    aliens_3.append(new_alien)

#for alien in aliens_3[:5]:
#    if alien['color'] == 'green':
#        alien['color'] = 'yellow'
#        alien['points'] = 10
#        alien['speed'] = 'medium'
#    elif alien['color'] == 'yellow':
#        alien['color'] = 'red'
#        alien['points'] = 15
#        alien['speed'] = 'fast'

for alien in aliens_3:
    print(alien)
