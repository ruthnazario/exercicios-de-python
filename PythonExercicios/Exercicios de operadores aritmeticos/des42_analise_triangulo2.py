print('='*35)
print('Analisador de Triângulo')
print('='*35)
primeiro = float(input('Primeiro segmento: '))
segundo = float(input('Segundo segmento: '))
terceiro = float(input('Terceiro segmento: '))
if primeiro < segundo + terceiro and segundo < primeiro + terceiro and terceiro < primeiro + segundo:
    print('Os segmentos acima PODEM formar triângulo')
    if primeiro == segundo == terceiro:
        print('Esse triangulo é um EQUILÁTERO!')
    elif primeiro != segundo != terceiro != primeiro:
        print('Esse triângulo é um ESCALENO!')
    else:
        print('Esse triângulo é ISÓSCELES!')
else:
    print('Os segmentos acima NÃO podem formar triângulo')

