numeroTabuada = int(input('Digite um numero para ver sua tabuada: '))
print('-'*12)
for contador in range(1, 11):
    print('{} x {:2} = {}'.format(numeroTabuada, contador, numeroTabuada*contador))
print('-'*12)  