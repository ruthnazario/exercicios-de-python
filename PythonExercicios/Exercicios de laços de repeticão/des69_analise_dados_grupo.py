maior18 = 0
homens = 0
mulheresMenos20 = 0
while True:
    print('-'*20)
    print('CADASTRE UMA PESSOA')
    print('-'*20)
    idade = int(input('Idade: '))
    sexo = ' ' #criei um espaço vazio de sexo
    while sexo not in 'MF':
        sexo = str(input('Sexo: [M/F]: ')).strip().upper()[0]
    continuar = ' '   
    while continuar not in 'SN':
        continuar = str(input('Quer continuar: [S/N]: ')).strip().upper()[0]
    if continuar == "N": 
            break
    if idade >= 18:
        maior18 += 1
    if sexo == 'M':
         homens +=1
    if idade <= 20 and sexo == 'F':
         mulheresMenos20 += 1
print(f'Foram cadastrados {maior18} pessoas com mais de 18 anos')
print(f'Foram cadastrados {homens} Homens') 
print(f'E Temos {mulheresMenos20} Mulheres com menos de 20 anos')


