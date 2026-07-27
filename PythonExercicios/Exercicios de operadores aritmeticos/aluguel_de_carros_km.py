km = float(input('Quantos km você rodou?: '))
dias = int(input('Quantos dias você usou?: '))
soma = (dias*60)+(km*0.15)
print('O valor a pagar pela locacão do carro é: R${:.2f}'.format(soma))