salario = float(input('Qual é o salário do funcionário? R$'))
if salario <= 1250:
    aumento = salario + (salario * 15 / 100)
else:
    aumento = salario + (salario * 10 / 100)
print ('O funcionário ganhava R${:.2f} passa a receber o aumento de R${:.2f}'.format(salario, aumento))