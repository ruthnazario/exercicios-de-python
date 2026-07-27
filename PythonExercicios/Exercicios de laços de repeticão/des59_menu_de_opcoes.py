from time import sleep
valor1 = int(input('Primeiro Valor: '))
valor2 = int(input('Segundo Valor: '))
opcao = 0
while opcao != 5:
    print('[ 1 ] Somar \n[ 2 ] Multiplicar \n[ 3 ] Maior \n[ 4 ] Novos Números \n[ 5 ] Sair do Programa')
    opcao = int(input('Qual a sua opção?: '))
    if opcao == 1:
        soma = valor1 + valor2
        print('soma de {} + {} é {}'.format(valor1, valor2, soma))
        print('=-'*15)
    elif opcao == 2:
        multiplicacao = valor1 * valor2
        print('A soma de {} x {} é {}'.format(valor1, valor2, multiplicacao))
        print('=-'*15)
    elif opcao == 3:
        if valor1 > valor2:
            maior = valor1
        else:
            maior = valor2
        print(f'Entre {valor1} e {valor2} o MAIOR valor é {maior}')
        print('=-'*15)
    elif opcao == 4:
        print('Informe os números novamente!')
        print('-'*30)
        valor1 = int(input('Primeiro Valor: '))
        valor2 = int(input('Segundo Valor: '))
        print('=-'*15)
sleep(1)
print('Fim do programa! Volte sempre.')