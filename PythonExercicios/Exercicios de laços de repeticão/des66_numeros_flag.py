numero = contador = soma = 0
while True:
    numero = int(input('Digite um numero [999 para parar]: '))
    if numero == 999:
        break
    contador = contador + 1
    soma += numero
print(f'você digitou {contador} números e a soma entre eles é de {soma}')
print('Fim, obrigada por usar o programa!')