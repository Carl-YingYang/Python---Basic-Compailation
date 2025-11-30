# Planet Weight Calculator

print("I have information for the following planets:\n 1. Mercury 2. Venus   3. Mars    4. Jupiter\n 5. Saturn  6. Uranus  7. Neptune\n")


planet = int(input('Enter the planet number '))
weight = float(input('Your weight in the earth: '))

if planet == 1:
    destination_weight = weight * 0.38
    print('Your weight in the mercury is', destination_weight)
elif planet == 2:
    destination_weight = weight * 0.91
    print('Your weight in the venus is', destination_weight)
elif planet == 3:
    destination_weight = weight * 0.38
    print('Your weight in the mars is', destination_weight)
elif planet == 4:
    destination_weight = weight * 2.53
    print('Your weight in the jupiter is', destination_weight)
elif planet == 5:
    destination_weight = weight * 1.07
    print('Your weight in the Saturn is', destination_weight)
elif planet == 6:
    destination_weight = weight * 0.89
    print('Your weight in the uranus is', destination_weight)
elif planet == 7:
    destination_weight = weight * 1.14
    print('Your weight in the neptune is', destination_weight)

else:
    print('Invalid planet')
