# Currency Converter: Convert Pesos, Soles, and Reais to USD

p = 0.00025
s = 0.30
r = 0.19

pesos = int(input('Enter your peso: '))
soles = int(input('Enter your soles: '))
reais = int(input('Enter you reasis: '))

usd = ((pesos * p) + (soles * s) + (reais * r))

print('USD:', usd)
