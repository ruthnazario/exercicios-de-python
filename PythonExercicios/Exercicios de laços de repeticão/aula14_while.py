'''for c in range(1, 10): 
    print(c)
print('FIM!')'''

'''c = 1
while c < 10:
    print(c)
    c = c+1'''

'''numero = 1
while numero != 0: #enquanto no numero for diferente de zero
    numero = int(input('Digite um valor: ')) # vai repetir ate tiver um valor 0
print('Fim!')'''

'''resposta = 'S' #Criei a condição que a resposta é igual a S - sim
while resposta == 'S': # quanto a resposta for igual a S - SIM.....
    numero = int(input('Digite um valor: '))
    resposta = str(input('Quer continuar? [S/N]')).upper()
print('FIM!')''' # se colocar N - nao, ele finaliza.

numero = 1
par = impar = 0
while numero != 0:
    numero = int(input('Digite um valor: '))
    if numero != 0: #para nao contar o numero 0 como par - no caso ele sera nulo na minha condição
        if numero % 2 == 0: # se o numero resto da divisao for divisivel por 2 e igual a zero...
            par += 1 # par recebe par + 1
        else:
            impar +=1
print('Você digitou {} numeros pares e {} numeros ímpares!'.format(par, impar))