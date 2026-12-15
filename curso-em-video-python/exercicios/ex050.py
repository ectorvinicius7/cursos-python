#Desenvolva um programa que leia seis números inteiros e mostre a soma apenas daqueles que forem pares.
#Se o valor digitado for ímpar, desconsidere-o.

cont = 0
soma = 0
for c in range(1, 7):
    numero = int(input(f'Digite o {c} valor:  '))
    if numero % 2 == 0:
        soma = soma + numero
        cont = cont + 1
print(f'Voce informou {cont} numeros PARES e a soma  foi {soma}. ')
