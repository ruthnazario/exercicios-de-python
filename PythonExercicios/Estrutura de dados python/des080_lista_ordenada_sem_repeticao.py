lista = []
for contador in range(0,5):
    numero = int(input('Digite um valor: '))
    if contador == 0 or numero > lista[-1]: # se for o primeiro ou ultimo vouu dar um append no valor
        lista.append(numero)
        print('Adicionado ao final da lista...')
    else:
        posicao = 0
        while posicao < len(lista): # enquanto a posicao for menor que o len da lista (pocisao 0 a 5
            if numero <= lista[posicao]:
                lista.insert(posicao, numero)
                print(f'Adicionado na posição {posicao} da lista...')
                break
            posicao += 1
print('=-'*25)
print(f'Os valores digitados em ordem foram {lista}')

