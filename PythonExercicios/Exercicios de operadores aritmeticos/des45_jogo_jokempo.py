from random import randint
from time import sleep
print('='* 20)
print ('{:.10}'.format('   JOKEMPÔ'))
print('='* 20)
print('''Suas opções:
      [ 0 ] PEDRA
      [ 1 ] PAPEL
      [ 2 ] TESOURA''')
jogador = int(input('Qual é a sua jogada? '))
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!')
print('-='*11)
opcoes = ('pedra', 'papel', 'tesoura')
computador = randint (0, 2)
print('Computador jogou {}'.format(opcoes[computador]))
print('Jogador jogou {}'.format(opcoes[jogador]))
print('-='*11)
if computador == 0: #computador jogou PEDRA
    if jogador == 0:
        print('EMPATE')
    elif jogador == 1:
        print('JOGADOR VENCEU')
    elif jogador == 2:
        print('COMPUTADOR VENCEU')
    else:
        print('JOGADA INVALIDA')
elif computador == 1:    #Computador jogou PAPEL
     if jogador == 0:
        print('COMPUTADOR VENCEU')
     elif jogador == 1:
        print('EMPATE')
     elif jogador == 2:
        print('JOGADOR VENCEU')
     else:
        print('JOGADA INVALIDA')
elif computador == 2:
    if jogador == 0:
        print('JOGADOR VENCEU')
    elif jogador == 1:
        print('COMPUTADOR VENCEU')
    elif jogador == 2:
        print('EMPATE')
    else:
        print('JOGADA INVALIDA')
