primeiroTermo = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
decimoTermo = primeiroTermo + (10-1) * razao #calculo para fazer uma PA
for numero in range(primeiroTermo, decimoTermo+razao, razao): 
    print('{} '.format(numero), end=' -> ') #end=' ' serve para deixar tudo na mesma linha
print('ACABOU')