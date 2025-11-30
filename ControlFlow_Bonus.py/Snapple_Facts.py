# Snapple Facts Generator

import random

num = random.randint(0, 5)

int(input('Enter your lucky number: '))


if num == 0:
    print('Flamingos turn pink from eating shrimp.')
elif num == 1:
    print(f'The only food that doesn\'t spoil is honey.')
elif num == 2:
    print('Shrimp can only swim backwards.')
elif num == 3:
    print(f'A taste bud\'s life span is about 10 days.')
elif num == 4:
    print('It is impossible to sneeze while sleeping.')
elif num == 5:
    print('It is illegal to sing off-key in North Carolina.')
else:
    print('Error')
