sexo = str(input('Informe seu sexo: [F/M]: ')).upper().strip()[0]
while sexo not in 'mMfF':
    sexo = str(input('Dados invalidos. Por favor, informe seu sexo: '))
print('Sexo {} registrado com sucesso!'.format(sexo))