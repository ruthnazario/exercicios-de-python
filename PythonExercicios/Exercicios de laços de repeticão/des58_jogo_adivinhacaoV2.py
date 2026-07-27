from random import randint
computador = randint (0, 10)
print('=-'*28)
print('Vou pensar em um numero entre 0 e 10, tente adivinhar')
print('=-'*28)
jogador = int(input('Em que numero eu pensei? '))
palpites = 0
acertou = False
while not acertou:
    jogador = int(input('Pense em outro número: '))
    palpites += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Tente um numero MAIOR.')
        elif jogador > computador:
            print('Tente um numero MENOR.')
print('ACERTOUUUU! Com {} tentativas, PARABÉNS!'.format(palpites))