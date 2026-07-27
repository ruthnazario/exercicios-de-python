from datetime import date #para importar o ano atual 
ano = int(input('Que ano você quer analisar? Coloque 0 para analisar o ano atual '))
if ano == 0: #se o usuario colocar 0 no ano
    ano = date.today().year #data de hoje e o ano - ele ira identificar o ano atual.
if ano % 4 == 0 and ano % 100 != ano % 400 == 0: #calculo para bissexto
    print('O ano {} é BISSEXTO'.format(ano))
else:
    print('O ano {} NÃO é BISSEXTO'.format(ano))
