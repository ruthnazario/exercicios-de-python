listanum = [] #criar uma lista pode usar tbm list() - sempre que criar uma lista começa com isso. 
maior = 0
menor = 0
for c in range(0,5): # precisa ler 5 valores, então o contador c vai ler de 0 a 5
    listanum.append(int(input(f'Digite um valor para a Posição {c}: '))) #quero adicionar os valores da lista  no meu input e pra isso uso o nome da lista+.append ()
    if c == 0: 
        maior = menor = listanum[c]
    else:
        if listanum[c] > maior:
            maior = listanum[c]
        if listanum[c] < menor:
            menor = listanum[c]
print('=-'*20)
print(f'Você digitou os valores{listanum}')
print(f'O MAIOR valor Digitado foi {maior} e esta na Posição' , end='')
for indice, valor in enumerate(listanum):
    if valor == maior:
        print(f'{indice}... ', end='')
print()
print(f'O MENOR valor Digitado foi {menor} e esta na Posição' , end='')
for indice, valor in enumerate(listanum):
    if valor == menor:
        print(f'{indice}... ', end='')
print()
