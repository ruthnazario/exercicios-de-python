print('{:40}'.format(' SUPERMERCADO BENTO ')) # para centralizar usar chaves { :=^ }e dois ponto com acento chapeu e  a quantidade de espaço / se quiser acrescentar = ou traço- ficara centralizado com o nome 
valorProduto = float(input('Valor do Produto: R$'))
print('FORMAS DE PAGAMENTO')
print('[1] á vista dinheiro/cheque \n[2] á vista no cartão \n[3] cartão parcelado em ate 2x \n[4] cartão parcelado em 3x ou mais')
formaPagamento = int(input('Qual a forma de pagamento: '))
dinheiroCheque = 1 
cartaoAvista = 2
cartao2x = 3
cartao3x = 4
if formaPagamento == 1:
    desconto = valorProduto - (valorProduto * 10 / 100)
    print('Sua compra de R$ {:.2f} vai custar R${:.2f} no final.'.format(valorProduto, desconto))
elif formaPagamento == 2:
    desconto2 = valorProduto - (valorProduto * 5 / 100)
    print('Sua compra de R$ {:.2f} vai custar R$ {:.2f} no final'.format(valorProduto, desconto2))
elif formaPagamento == 4:
     parcela = int(input('Quantas parcelas?: '))
     acrescimo20 = valorProduto * 1.20 #valor de 20% a mais
     somaParcela = acrescimo20 / parcela
     print('Sua compra será parcelada em {}x de {:.2f} COM JUROS'.format(parcela, somaParcela))
     print('Sua compra de R$ {:.2f} vai custar R$ {:.2f} no final'.format(valorProduto,acrescimo20))
elif formaPagamento==3:
    formaPagamento==valorProduto
    print('Sua compra parcelado em 2x SEM JUROS será no valor de {:.2f}'.format(valorProduto))
    print('Sua compra fica no valor {:.2f}'.format(valorProduto))
else:
    total = valorProduto
    print('OPÇÃO INVALIDA DE PAGAMENTO, TENTE NOVAMENTE')
