#Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando o jogador perder,
#mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

from random import randint

vitorias = 0
print('=-'*15)
print('Vamos jogar [PAR OU ÍMPAR!!!] ')
print('=-'*15)
while True:
    jogador = int(input('Diga um valor: '))
    computador = randint(0, 10)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('PAR ou ÍMPAR? [P/I] ')).strip().upper()[0]
    print(f'Voce jogou {jogador} e o computador jogou {computador}, o total foi {total}. ', end='')
    print('Deu par' if total % 2 == 0 else 'Deu ímpar')
    if tipo == 'P':
        if total % 2 == 0:
            print('Voce Venceu! ')
            vitorias += 1
        else:
            print('Voce perdeu. ')
            break
    elif tipo == 'I':
        if total % 2 == 0:
            print('Voce venceu. ')
            vitorias += 1
        else:
            print('Voce perdeu. ')
            break
    print('Vamos jogar novamente... ')
print(f'Fim de jogo. Voce venceu {vitorias} Vezes! ')

