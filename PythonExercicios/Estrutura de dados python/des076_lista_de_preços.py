listagem = ('PRETO SÃO GABRIEL', 900,
            'VERDE UBATUBA', 700,
            'QUARTZO BRANCO', 2000,
            'M.TRAVERTINO', 800)
print('-' * 40)
print('TABELA DE PREÇOS RUTH MÁRMORES')
print('-' * 40)
for posicao in range (0, len(listagem)): #vai começar na posicao 0 e listar 
    if posicao % 2 == 0:
        print(f'{listagem[posicao]:.<30}', end='')
    else:
        print(f'R${listagem[posicao]:>7.2f}')
print('-'*40)