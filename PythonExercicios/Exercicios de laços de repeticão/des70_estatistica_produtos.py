SomaTotal = maisCaro = maisbarato =  contador = 0
barato = ' ' #variavel para saber o produtado mais barato 
while True:
    print('-'*25)
    print('LOJÃO DA RUTH')
    print('-'*25)
    produto = str(input('Nome do Produto: '))
    preco = float(input('Preço: R$'))
    contador += 1 # contador para contar o produto mais barato 
    SomaTotal += preco
    if preco >= 1000: # para saber os produtos mais de mil 
        maisCaro += 1 
    if contador == 1: # para saber o produto mais barato 
        maisbarato = preco
        barato = produto #variavel para saber o produto mais barato 
    else:
        if preco < maisbarato:
            maisbarato = preco
            barato = produto 
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Quer continuar? [S/N]: ')).strip()[0].upper()
    if continuar == 'N':
        break
print('FIM DAS COMPRAS')
print(f'O total da compra foi de R${SomaTotal:.2f}')
print(f'Temos {maisCaro} produto(s) custando mais de R$1000,00 reais')
print(f'O produto mais barato foi {barato} que custa R${maisbarato:.2f}')