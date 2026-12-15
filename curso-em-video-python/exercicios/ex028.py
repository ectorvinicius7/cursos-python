#Escreva um programa que faça o computador “pensar” em um número inteiro entre 0 e 5
# e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.
#O programa deverá escrever na tela se o usuário venceu ou perdeu.

from random import randint
numero_aleatorio= randint(0, 5)
numero = int(input('Vou pensar em um número entre 0 e 5, tente adivinhar qual é: '))
if numero_aleatorio == numero:
    print('Parabéns, voce acertou! ')
else:
    print('Voce errou, tente novamente! ')



