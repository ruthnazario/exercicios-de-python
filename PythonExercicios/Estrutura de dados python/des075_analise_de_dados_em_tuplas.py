numero =(int(input('Digite um número: ')),
        int(input('Digite outro número: ')),
        int(input('Digite mais um número: ')),
        int(input('Digite o último número: ')))
print(f'Você digitou os valores {numero}')
print(f'O valor 9 apareceu {numero.count(9)} vezes') # contando qauntas vezes apareceu o numero 9
if 3 in numero:
    print(f'O valor 3 apareceu na {numero.index(3)+1} posição')
else:
    print('O Valor 3 não foi digitado')
print('Os numeros pares são: ', end='')
for valor in numero:  # condição para os numeros pares 
    if valor % 2 == 0:
        print(valor, end='')