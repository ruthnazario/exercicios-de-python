velocidade = float(input('Qual a velocidade atual do carro? '))
if velocidade > 80:
    print('MULTADO! Você excedeu o limite permitido que é de 80Km/h ')
    multa = velocidade - 80 
    total = multa * 7
    print('O valor da Multa a pagar será R$ {:.2f}'.format(total))
print('Tenha um bom dia! Dirija com segurança!')