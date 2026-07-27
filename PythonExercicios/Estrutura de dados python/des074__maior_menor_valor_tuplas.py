from random import randint
numero = (randint(1,10), randint(1,10), randint(1,10),
          randint(1,10), randint(1,10),)
print('Os Valores sorteados foram: ', end='')
for n in numero:
    print(f'{n}', end='')
print(f'\no MAIOR valor sorteado foi {max(numero)}') # max () maior 
print(f'o MENOR valor sortado foi {min(numero)} ') # min () menor