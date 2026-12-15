#Desenvolva um programa que pergunte a distância de uma viagem em Km.
#Calcule o preço da passagem, cobrando R$0,50 por Km para viagens de até 200Km e R$0,45 parta viagens mais longas.

distancia = int(input('Qual a distancia da viagem Km/h: '))
taxa1 = distancia * 0.50
taxa2 = distancia * 0.45
if distancia <= 200:
    print(f'Sua viagem tem uma distancia de {distancia}km. ')
    print(f'O valor da passagem ficará: R${taxa1:.2f} ')
else:
    print(f'Sua viagem tem uma distacia de {distancia}km. ')
    print(f'O vakir da passagem será R${taxa2:.2f} ')