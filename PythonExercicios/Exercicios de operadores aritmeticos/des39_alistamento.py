from datetime import datetime
anoAtual = datetime.now().year
print ('''Qual o é o seu gênero'
[1]MASCULINO 
[2]FEMININO''')
genero = str(input('Seu genero: '))
masc = genero == 1
fem = genero == 2
anoNascimento = int(input('Ano de nacimento: '))
idade = anoAtual - anoNascimento
print('Quem nasceu no ano de {} tem {} anos em {}'.format(anoNascimento, idade, anoAtual))
alistamento = 18 
tempoFaltaAlistamento = idade - alistamento
tempoFaltaAlistamento2 = alistamento - idade #pra nao ficar negativo 
anoParaAlistar2 = anoAtual + tempoFaltaAlistamento2
anoParaAlistar = anoAtual - tempoFaltaAlistamento
if genero == fem:
    print('Você é MULHER, não é obrigatorio se alistar!')
elif genero == masc:
    if idade < alistamento:
        print('você ainda não tem 18 anos, faltam {} anos para se alistar'.format(tempoFaltaAlistamento2))
        print('Seu alistamento será em {}'.format(anoParaAlistar2))
    elif idade == 18:
        print('Você TEM que se ALISTAR IMEDIATAMENTE!')
    else:
        print('Você ja deveria ter se alistado a {} anos'.format(tempoFaltaAlistamento))
        print('Seu alistamento deveria ter sido em {}'.format(anoParaAlistar))
