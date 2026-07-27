termos = int(input('Quantos termos você quer mostrar?: '))
primeiroTermo = 0
segundoTermo = 1
print('˜'*30)
print(f'{primeiroTermo} → {segundoTermo}', end='')
contador = 3
while contador <= termos:
    terceiroTermo = primeiroTermo + segundoTermo
    print(f' → {terceiroTermo}', end='')
    primeiroTermo = segundoTermo
    segundoTermo = terceiroTermo
    contador += 1
print(' → FIM')