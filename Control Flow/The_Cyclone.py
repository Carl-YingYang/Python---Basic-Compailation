# The Cyclone Ride Eligibility Checker

cm = int(input('Enter your cm: '))
credits = int(input('Enter your credit: '))

if cm >= 137 and credits >= 10:
    print('Enjoy the ride')

elif cm < 137 and credits >= 10:
    print('You are not tall enough to ride')

elif cm >= 137 and credits < 10:
    print('You dont have enough credits')

else:
    print('they have not met either requirement')
