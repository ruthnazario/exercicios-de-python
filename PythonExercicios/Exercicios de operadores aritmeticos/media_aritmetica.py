primeiraNota = float(input('Primeira nota do aluno: '))
segundaNota = float(input('Digite a segunda nota do aluno: '))
soma=primeiraNota+segundaNota
media=soma/2
print('A média entre {:.1f} e {:.1f} é igual a {:.1f}'.format(primeiraNota, segundaNota, media))