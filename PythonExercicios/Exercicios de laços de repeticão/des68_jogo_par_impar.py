from random import randint
v = 0
while True:
    jogador = int(input('Diga um valor: '))
    computador = randint (0, 10)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
       tipo = str(input('Par ou ímpar ? [P/I]')).strip().upper()
    print(f'Voce jogou {jogador} e o computador {computador}. Total de {total}', end= '')
    print('DEU PAR' if total % 2 == 0 else 'DEU ÍMPAR')
    if tipo == 'P':
         if total % 2 == 0:
             print('Voce GANHOU!')
             v +=1
         else:
             print('Voce PERDEU!')
             break
    elif tipo == 'I':
        if total % 2 == 1:
            print('Voce VENCEU!')
            v += 1
        else:
            print('voce PERDEU!!')
    print('Vamos jogar novamente')
