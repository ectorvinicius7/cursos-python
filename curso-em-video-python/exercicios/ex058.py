#Melhore o jogo do DESAFIO 28 onde o computador vai “pensar” em um número entre 0 e 10.
#Só que agora o jogador vai tentar adivinhar até acertar,
#mostrando no final quantos palpites foram necessários para vencer.

from random import randint
palpite = 0
n_aleatorio = randint(0, 10)
acertou = False
while not acertou:
    jogador = int(input('Qual o seu palpite? '))
    palpite += 1
    if jogador == n_aleatorio:
        acertou = True
    else:
        if jogador < n_aleatorio:
            print('Mais... ')
        elif jogador > n_aleatorio:
            print('Menos... ')
print('Acertou! ')
print(f'Voce precisou de {palpite} palpiltes para acertar! ')





