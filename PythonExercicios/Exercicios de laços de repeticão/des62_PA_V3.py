print('Gerador de PA')
print('-='*12)
primeiroTermo = int(input('Primeiro termo: '))
razao = int(input('Razão da PA: '))
termo = primeiroTermo
contador = 1
total = 0
maisTermos = 10
while maisTermos !=0:
    total = total + maisTermos
    while contador <= total:
        print(f'{termo} → ', end='')
        termo = termo + razao
        contador += 1
    print('PAUSA')
    maisTermos = int(input('Quantos termos você quer mostrar a mais?: '))
print(f'Progressão finaliza com {total} termos mostrados')