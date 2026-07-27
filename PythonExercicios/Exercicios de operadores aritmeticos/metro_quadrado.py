largura=float(input('Largura da parede: '))
altura=float(input('Altura da parede: '))
soma=largura*altura
tinta=soma/2
print('Sua parede tem a dimensão de {} x {} e a área total é de {}m².'.format(largura, altura, soma))
print('Para pintar essa parede, você precisará de {:.2f}l de tinta'.format(tinta))