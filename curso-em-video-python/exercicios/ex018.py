#Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.
import math
angulo = float(input('Digite um calor para ver seu seno, cosseno e tangente: '))
seno = math.sin(math.radians(angulo))
cosseno = math.cos(math.radians(angulo))
tangente = math.tan(math.radians(angulo))
print(f'O angulo de {angulo} ')
print(f'Tem o seno de {seno:.2f} ')
print(f'Cosseno {cosseno:.2f} ')
print(f'Tangente {tangente:.2f} ')
