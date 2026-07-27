from datetime import date
anoAtual = date.today().year #pegar o ano atual 
totalMaior = 0 #criei uma condição para contar quantas pessoas sao maiores 
totalMenor = 0 #criei uma condição para contar quantas pessoas sao menores
for ano in range(1, 8):
    anoNascimento = int(input('Em que ano a {}ª pessoa nasceu?:'.format(ano)))
    idade = anoAtual - anoNascimento
    if idade >= 21:
        totalMaior += 1
    else:
        totalMenor += 1
print('Ao todo tivemos {} Maiores de idade'.format(totalMaior))
print('E tambem tivemos {} pessoa(s) menore(s) de idade'.format(totalMenor))