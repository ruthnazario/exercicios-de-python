import math
oposto = float(input('comprimento do cateto oposto: '))
adjacente = float(input('comprimento do cateto adjacente: '))
hipotenusa = math.hypot(oposto, adjacente)
print('A hipotenusa vai medir {:.2f}'.format(hipotenusa))