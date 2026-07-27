valores = []
while True:
    valores.append(int(input('Digite um valor: ')))
    resposta = str(input('Quer continuar? [S/N] '))
    if resposta in 'Nn':
        break
print('-='*25)
print(f'Voce digitou {len(valores)} elementos')
valores.sort(reverse=True) #ordem dos numeros decrescente usa o reverse=True dentro com sort()
print(f'Os valores em ordem decrescente são {valores}')
if 5 in valores:
    print('O valor 5 faz parte da Lista!')
else:
    print('O valor 5 não foi encontrado na lista!')