times = ('Palmeiras', 'Flamengo', 'Fluminense', 'Bragantino', 'Athetico-PR', 
         'Bahia', 'Coritiba', 'Sao Paulo', 'Botafogo', 'EC Vitoria', 
         'Atletico-MG', 'Corinthias', 'Cruzeiro', 'Internacional', 
         'Santos', 'Gremio', 'Vasco',
         'Mirasol', 'Remo', 'Chapecoense')
print('-='*50)
print(f'Lista de Times do Brasileirão: {times}')
print('-='*50)
print(f'Os 5 primeiros colocados são: {times[0:5]}')
print('-='*50)
print(f'Os Ultimos 4 colocados são: {times[-4:]}')
print('-='*50)
print(f'Times em Ordem Alfabética: {sorted(times)}')
print('-='*50)
print(f'O Time Chapecoense está na {times.index("Chapecoense")+1} Posição')
