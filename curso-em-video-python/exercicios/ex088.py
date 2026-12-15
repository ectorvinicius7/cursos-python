#Faça um programa que ajude um jogador da MEGA SENA a criar palpites.
#O programa vai perguntar quantos jogos serão gerados
#e vai sortear 6 números entre 1 e 60 para cada jogo, cadastrando tudo em uma lista composta.

from random import randint
from time import sleep
lista = list()
jogos = list()
print('-'*30)
print('     SORTEIO DA MEGA SENA')
print('-'*30)
quantidade = int(input('Quantos jogos voce quer quer eu sortei?'))
total = 1
while total <= quantidade:
    cont = 0
    while True:
        numero = randint(1, 60)
        if numero not in lista:
            lista.append(numero)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    total += 1
print('-='*3, f'     SORTEANDO {quantidade} JOGOS      ', '-='*3)
for i, l in enumerate(jogos):
    print(f'Jogos {i+1}: {l}:')
    sleep(1)
print('-='*5, f'< BOA SORTE! > ' ,'-='*5)