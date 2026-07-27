import math
angulo = float(input('Digite o angulo: '))
seno = math.sin(math.radians(angulo))
cos = math.cos(math.radians(angulo))
tan = math.tan(math.radians(angulo))
print('O ângulo digitado {} tem o SENO de {:.2f}'.format(angulo, seno))
print('O ângulo digitado {} tem o COSSENO de {:.2f}'.format (angulo, cos))
print('O ângulo digitado {} tem o TANGENTE de {:.2f}'. format(angulo, tan))