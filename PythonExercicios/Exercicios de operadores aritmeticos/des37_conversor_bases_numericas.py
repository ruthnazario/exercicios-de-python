numero_inteiro = int(input('Digite um número inteiro: '))
print('''Escolha uma das bases para conversão:')
[ 1 ] converter para BINÁRIO')
[ 2 ] converter para OCTAL')
[ 3 ] converter para HEXADECIMAL''')
escolha_numero = int(input('Sua Opção: '))
if escolha_numero == 1:
    print('{} convertido para BINÁRIO é igual a {}'.format(numero_inteiro, bin(numero_inteiro)[2:]))
elif escolha_numero == 2:
    print('{} convertido para OCTAL é igual a {}'.format(numero_inteiro, oct(numero_inteiro)[2:]))
elif escolha_numero == 3:
    print('{} convertido para HEXADECIAL é igual a {}'.format(numero_inteiro, hex(numero_inteiro)[2:]))
