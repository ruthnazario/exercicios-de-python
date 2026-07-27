from datetime import date
anoAtleta = int(input('Ano de Nascimento: '))
anoAtual = date.today().year
idadeAtleta = anoAtual - anoAtleta
print('O atleta tem {} anos'.format(idadeAtleta))
if idadeAtleta <= 9:
    print('Classificação: MIRIM')
elif idadeAtleta >= 10 and idadeAtleta <= 14:
    print('Classificacão: INFANTIL')
elif idadeAtleta >= 15 and idadeAtleta <= 19:
    print('Classificacão: JUNIOR')
elif idadeAtleta == 20:
    print('Classificação: SÊNIOR')
else:
    print('Classificação: MASTER')