salario = float(input('Qual é o salário do Funcionário? R$'))
soma = salario*15
aumento = soma/100
total = aumento+salario
print('Um funcionário que ganhava R${:.2f} teve um aumento de 15% R${:.2f} e passa a receber R${:.2f}'.format(salario, aumento, total))
