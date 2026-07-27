numero = contador = soma = media = 0
lista = []
pergunta = 's'
while pergunta in 'Ss':
    numero = int(input('Digite um numero: '))
    pergunta = str(input('Deseja continuar?[S/N]: '.upper().strip()))
    contador = contador + 1
    soma = soma + numero
    media = soma / contador
    lista += [numero]
print(f'Você digitou {contador} números e a média foi {media:.2f} ')
print(f'O maior valor digitado foi {max(lista)}')
print(f'O menor valor digitado foi {min(lista)}')