somaidade = 0 #criei a variavel para fazer a soma de idade
mediaIdade = 0 #criei a variavel para a media de idade do grupo todo
maiorIdadeHomem = 0 #criei a variavel para saber qual idade do homem mais velho
nomeDoMaisVelho = '' #criei a variavel para saber o nome do homem mais velho
mulher20 = 0
for pessoas in range(1, 5): #primeiro comando - crei a variavel para gerar 4x 
    print('------{}ªPESSOA--------'.format(pessoas))
    nome = str(input('Nome: '))
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')) #finaliza aqui o primeiro comando.
    somaidade = somaidade + idade #soma da media do grupo
    if pessoas == 1 and sexo in 'Mm': # condição para saber o nome do homem mais velho
        maiorIdadeHomem = idade
        nomeDoMaisVelho = nome
    if sexo in 'Mm'and idade > maiorIdadeHomem: #condição para saber a idade do homem mais velho
        maiorIdadeHomem = idade
        nomeDoMaisVelho = nome
    if sexo in 'Ff'and idade > 20: #condiçao para saber quantas mulhres são menores que 20 anos
        mulher20 += 1
mediaIdade = somaidade / 4 #calculo para somar a media da idade do grupo todo
print('A média de idade do grupo é de {} anos'.format(mediaIdade))
print('O homem mais velho tem {} anos e se chama {}'.format(maiorIdadeHomem, nomeDoMaisVelho))
print('Ao todo são {} mulheres menores de 20 anos'.format(mulher20))