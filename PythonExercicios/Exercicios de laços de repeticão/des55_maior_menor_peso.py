maiorPeso = 0
menorPeso = 0
for medidas in range(1, 6):
    peso = float(input('Peso da {}ª pessoa: '.format(medidas)))
    if medidas == 1:
        maiorPeso = peso
        menorPeso = peso
    else:
        if peso > maiorPeso:
            maiorPeso = peso
        if peso < menorPeso:
            menorPeso = peso
print('O Maior peso lido foi de {}Kg'.format(maiorPeso))
print('O Menor peso lido foi de {}Kg'.format(menorPeso))