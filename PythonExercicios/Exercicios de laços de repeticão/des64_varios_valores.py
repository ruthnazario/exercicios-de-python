numero = contador = soma = 0
while numero != 999:
    numero = int(input('Digite um numero: [999 para parar]: '))
    if numero != 999:
        soma = soma + numero
        contador = contador + 1 #pode usar - contador += 1
print(f'Você digitou {contador} números e a soma entre eles é de {soma}.')