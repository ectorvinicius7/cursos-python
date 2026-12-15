#Crie um programa que faça o computador jogar Jokenpô com você.
from queue import PriorityQueue
from random import randint
itens = ('pedra', 'papel', 'tesoura')
print('''Suas opções: 
[0] Pedra
[1] Papel 
[2] Tesoura. ''')
print('-=' *10)
computador = randint(0, 2)
jogador = int(input('Qual é a sua jogada? '))
print('-='*10)
print(f'Computador jogou {(itens[computador])} ')
print(f'jogador jogou {(itens[jogador])} ')
print('-='*10)
if computador == 0:
    if jogador == 0:
        print('EMPATE. ')
    elif jogador == 1:
        print('VOCE VENCEU. ')
    elif jogador == 2:
        print('VOCE PERDEU. ')
    else:
        print('JOGADA INVALIDA! ')
elif jogador == 1:
    if jogador == 0:
        print('VOCE PERDEU. ')
    elif jogador == 1:
        print('EMPATE')
    elif jogador == 2:
        print('VOCE VENCEU.')
    else:
        print('JOGADA INVALIDA! ')
elif computador == 2:
    if jogador == 0:
        print('VOCE VENCEU')
    elif jogador == 1:
        print('VOCE PERDEU. ')
    elif jogador == 2:
        print('EMPATE. ')
    else:
        print('JOGADA INVALIDA. ')