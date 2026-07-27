primeiraNota = float(input('Primeira Nota: '))
segundaNota = float(input('Segunda Nota: '))
mediaNota = (primeiraNota + segundaNota) / 2
print('A nota {} e {} tem a média de {}'.format(primeiraNota, segundaNota, mediaNota))
if mediaNota < 5.0:
    print('O aluno foi REPROVADO!')
elif mediaNota >= 5.0 and mediaNota< 6.9:
    print('O aluno ficou de RECUPERAÇÃO')
else:
    print('O aluno foi APROVADO!')
