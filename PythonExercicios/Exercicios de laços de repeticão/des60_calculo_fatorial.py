numero = int(input('Digite um numero para calcular seu valor Fatorial: '))
sequencia = numero
fatorial = 1
print(f'calculando {numero}! =', end='')
while sequencia > 0:
     print(f'{sequencia}', end='')
     print(' x ' if sequencia> 1 else ' = ', end='')
     fatorial = fatorial*sequencia # ou pode usar - fatorial *= sequencia
     sequencia -= 1
print(f'{fatorial}')

'''
from math import factorial
numero = int(input('Digite um numero: '))
fatorial = factorial(numero)
print(f'O fatorial de {numero} é {fatorial}')
'''

