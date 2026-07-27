numeros = list()
while True:
    numeros = int(input('Digite um número: '))
    resposta = str(input('Quer continuar? [S/N]: '))
    if resposta in 'nN':
        break
print('-='*25)
print(f'A lista completa é: {numeros}')