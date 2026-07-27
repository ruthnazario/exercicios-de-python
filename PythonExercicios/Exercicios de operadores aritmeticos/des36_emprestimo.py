valorCasa = int(input('Valor da casa: R$'))
salarioComprador = float(input('Salário do Comprador: R$'))
financiamento = int(input('Quantos anos de financiamento: '))
soma = financiamento * 12
prestaçao = valorCasa / soma
percentual = 30 
valorPorcentagem = salarioComprador *30/100
if prestaçao <= valorPorcentagem:
    print('Emprestimo APROVADO!')
else:
    print('Emprestimo NEGADO!!')
print('Para pagar uma casa de R${:.2f} em {} anos a prestação será de R${:.2f} '.format(valorCasa, financiamento, prestaçao))