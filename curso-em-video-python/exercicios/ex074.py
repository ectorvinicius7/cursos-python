#Exercício Python 074: Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla.
#Depois disso, mostre a listagem de números gerados e também indique o menor e o maior valor que estão na tupla.

import random
valor = tuple(random.randint(1, 100) for c in range(5))
print(valor)
print(f'O menor valor é {min(valor)}')
print(f'O maior valor é {max(valor)}')
