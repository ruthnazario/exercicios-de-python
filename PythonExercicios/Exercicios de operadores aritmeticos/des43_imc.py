pesoCoporal = float(input('Qual é o seu peso? (Kg): '))
altura = float(input('Qual a sua altura? (m): '))
imc = pesoCoporal / (altura ** 2)
print('O seu IMC é: {:.1f} '.format(imc))
if imc < 18.5:
    print('Você esta ABAIXO DO PESO')
elif imc >= 18.5 and imc < 25:
    print('PARABÉNS, Você esta no Peso IDEAL')
elif imc >= 25 and imc < 30:
    print('Você esta em SOBREPESO')
elif imc > 30 and imc < 40:
    print('ATENÇÃO Você esta OBESO!')
else:
    print('ATENÇÃO Você esta com OBESIDADE MORBITA!')