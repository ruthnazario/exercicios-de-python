numero_inteiro = int(input('Digite um numero qualquer: '))
resultado = numero_inteiro % 2 #verificar se o n. é par ou impar - resto da divisao por 2 
if resultado == 0: # o resultado igual a zero - se o resto for 0 o numero é par 
    print('O número {} é PAR'.format(numero_inteiro))
else:
    print('O número {} é ÍMPAR'.format(numero_inteiro))