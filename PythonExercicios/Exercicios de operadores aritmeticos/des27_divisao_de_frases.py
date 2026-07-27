nome_completo=str(input('Digite seu nome completo: ')).strip()
lista_nome = nome_completo.split()
primeiro_nome = lista_nome[0]
segundo_nome = lista_nome[-1]
print('Muito prazer em te conhecer! ')
print('Seu primeiro nome é {}'.format(primeiro_nome))
print('Seu último nome é {}'.format(segundo_nome))