numeroInteiro = int(input('Digite um numero: ')) # numero primo so é divisivel por 1 ou por ele mesmo 
divisiveis = 0 #variavel para saber o numero de divisiveis
for contador in range(1, numeroInteiro + 1):
    if numeroInteiro % contador == 0:
        print('\033[33m', end='') # vai ficar amarelo se for DIVISIVEL 
        divisiveis += 1 # divisiveis recebe + 1
    else:
        print('\033[31m', end='') #vai fica VERMELHO se NAO FOR DIVISIVEL
    print('{} '.format(contador), end='') #vai contar do 1 ate o numero digitado
print('\n\033O número {} foi divisível {} vezes'.format(numeroInteiro, divisiveis)) #\n\033 para voltar a cor natural 
if divisiveis == 2:
    print('E por isso ele é PRIMO')
else:
    print('E por isso NÃO é PRIMO')