alien_0 = {'color': 'green', 'points': 5, 'speed': 2}

points = alien_0['points']
alien_0['x_position'] = 0
alien_0['y_position'] = 25
alien_0['color'] = 'yellow'
alien_0['x_position'] += alien_0['speed']

del alien_0['color']

alien_color = alien_0.get('color')

print(alien_color)
