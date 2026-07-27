frase = str(input('Digite uma frase: ')).strip() .upper() # tirar os espaços / upper tudo maiuscula
palavra = frase.split() #separa as palavras em uma lista 
junto = ''.join(palavra)#juntar todas as palavras eliminando todos os espaços
inverso = '' #
for letra in range(len(junto) -1, -1, -1): #INVERSO das palavras
    inverso += junto [letra]
print('O inverso de {} é {}'.format(junto, inverso))
if inverso == junto:
    print('Temos um PALÍNDROMO!')
else:
    print('A frase digitada NÃO é um PALÍNDROMO')