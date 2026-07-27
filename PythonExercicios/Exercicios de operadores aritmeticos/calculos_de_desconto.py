preço=float(input('Qual é o preço do produto?  R$'))
novo = (preço * 5 / 100)
desconto = (preço-novo)
print ('O produto que custava R${:.2f}, na promocão com desconto de 5% custará R${:.2f}'.format(preço, desconto))