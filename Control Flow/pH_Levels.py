# Determine if a solution is Acidic, Basic, or Neutral based on its pH level

ph = int(input('Input the pH: '))

if ph > 7:
    print('Basic')
elif ph < 7:
    print('Acidic')
else:
    print('Neutral')
