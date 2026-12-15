#Exercício Python 73: Crie uma tupla preenchida com os 20 primeiros colocados da
#Tabela do Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:
#a) Os 5 primeiros times.
#b) Os últimos 4 colocados.
#c) Times em ordem alfabética.
#d) Em que posição está o time da Chapecoense.

clubes = ('Corinthians', 'Palmeiras', 'Santos', 'Grêmio', 'Cruzeiro', 'Flamengo',
          'Vasco', 'Chapecoense', 'Atletico-MG', 'Botafogo', 'Atletico-PR', 'Bahia', 'São Paulo',
          'Fluminense', 'Sport Recife', 'EC Vitória', 'Coritiba', 'Avaí',
          'Ponte Preta', 'Atlético-GO' )
print('='*20)
print(f'Lista de times do brasileião {clubes}')
print('='*20)
print(f'Os 5 primeiros Colocados são: {clubes[0:5]}')
print('='*20)
print(f'Os últimos 4 colocados são: {clubes[16:]} ')
print('='*20)
print(f'Clubes em ordem alfabética: {sorted(clubes)}')
print('='*20)
print(f'O chapecoense está na {clubes.index('Chapecoense')+1}ª posição. ')
print('='*20)
print('Até a proxima! ')