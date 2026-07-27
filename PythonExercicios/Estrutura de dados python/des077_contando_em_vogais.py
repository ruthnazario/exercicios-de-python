palavras = ('Jesus', 'fe', 'amor', 
            'gratidao', 'graça', 'begnidade', 
            'seguro', 'confiança', 'felicidade',
            'respeito', 'paz', 'fidelidade', 'generosidade','misericordia')
for palavra in palavras:
    print(f'\nNa palavra {palavra.upper()} temos ', end='') # \n quebrar linda / .upper() letra maiuscula
    for letras in palavra:
        if letras.lower() in 'aeiou': #.lower() - minusculo / vogais 'aeiou' - se a letra jogada para minusculo for dentro de a e i o u 
            print(letras, end='') # escreve a letra