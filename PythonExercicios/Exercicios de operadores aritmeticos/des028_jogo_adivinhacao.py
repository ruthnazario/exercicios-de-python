from random import randint
from time import sleep #sleep faz o programa esperar alguns segundos para dar o resultado 
computador = randint(0, 5) #faz o computador "PENSAR"
print('-=-'* 20)
print('Vou pensar em um número entre 0 e 5. Tente adivinhar...')
print('-=-'* 20)
jogador = int(input('Em que número pensei ? ')) #Jogador tenta adivinhar 
print('PROCESSANDO...') #Acrescenta mais um print para colocar o metodo sleep 
sleep(2) # coloca quantos segundos ira esperar 
if jogador == computador: #if(se) o jogador colocar o numero == igual ao computador
    print('PARABÉNS! Você conseguiu me vencer!')
else: #(senao) colocar o numero igual do computador
    print('GANHEI! Eu pensei no número {} e não no {} '.format(computador, jogador))
