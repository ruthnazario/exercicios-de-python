primeiro_numero = int(input('Digite o primeiro número: '))
segundo_numero = int(input('Digite o segundo número: '))
terceiro_numero = int(input('Digite o terceiro número: '))
#Verificando quem é menor numero
menor = primeiro_numero #escolhi que o primeiro numero sera menor 
if segundo_numero<primeiro_numero and segundo_numero<terceiro_numero: #se o segundo numero for menor que o primeiro numero e o segundo numero for menor que o terceiro numero 
    menor = segundo_numero # o segundo nuemro sera menor 
if terceiro_numero < primeiro_numero and terceiro_numero<segundo_numero:
    menor = terceiro_numero
#Verificando quem é o maior numero
if segundo_numero>primeiro_numero and segundo_numero>terceiro_numero:
    maior = segundo_numero
if segundo_numero>primeiro_numero and terceiro_numero>segundo_numero:
    maior = terceiro_numero
print('O menor número digitado foi {}'.format(menor))
print('O maior número digitado foi {}'.format(maior))