somaNumeros = 0
contador = 0
for NumeroPar in range(1, 7):
    numeroInteiro = int(input('Digite o {} valor: '.format(NumeroPar)))
    if numeroInteiro % 2 == 0:
        somaNumeros += numeroInteiro
        contador = contador + 1
print('A soma total dos {} valores PARES é de {}'.format(contador, somaNumeros))