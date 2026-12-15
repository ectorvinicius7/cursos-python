#Crie um programa que leia um número inteiro e mostre na tela se ele é PAR ou ÍMPAR.

numero = int(input('Digite um valor: '))
resultado = numero % 2
if resultado == 0:
    print('É par! ')
else:
    print('E ímpar. ')