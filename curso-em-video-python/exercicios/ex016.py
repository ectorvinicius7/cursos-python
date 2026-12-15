#Crie um programa que leia um número Real qualquer pelo teclado e mostre na tela a sua porção Inteira.
from math import trunc
número = float(input('Digite um número para ver sua porção inteira: '))
inteiro = trunc(número)
print(f'Seu valor é {número} e a sua porção inteira é {inteiro}. ')


