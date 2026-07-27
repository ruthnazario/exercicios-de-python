# num = [2, 5, 9, 1]
# num[2]=3 # substiruir a 2 posicão por 3 
# num.append(7) # adicionar mais elementos na lista
# num.sort(reverse=True) # organizar do maior para o menor numero
# num.insert(2, 0) #na posição 2 inserir o numero 0 
# num.pop() # pop() remove o ultimo elemento / .pop(1) colocar o numero dentro remove a posição que pede
# #num.remove (2) - manda remover o valor 2 
# print(num)
# print(f'essa lista tem {len(num)} elementos.') #quantidade de elementos len conta

valores = []
for cont in range(0, 5):
    valores.append(int(input('Digite um valor: ')))
#valores.append(5)
#valores.append(9)
#valores.append(4)
for c, v in enumerate(valores):
    print(f' Na posição {c} encontrei o valor {v}!')
print('Cheguei ao final da lista')