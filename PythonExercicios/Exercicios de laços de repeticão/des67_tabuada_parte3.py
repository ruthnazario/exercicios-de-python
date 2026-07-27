while True:
    numeroTabuada = int(input('Quer ver a tabuada de qual valor?: '))
    print('-'*35)
    if numeroTabuada < 0:
        break
    for contador in range(1, 11):
        print(f'{numeroTabuada} x {contador:2} = {numeroTabuada*contador}')
    print('-'*35)
print('PROGRAMA TABUADA ENCERRADO!')