soma = 0
contador = 0
for numerosImpares in range(1, 501, 2):
    if numerosImpares % 3 == 0:
            contador = contador + 1
            soma = soma + numerosImpares
print('A soma de todos os {} valores solicitados é de {}'.format(contador, soma))