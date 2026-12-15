#Escreva um programa que leia dois números inteiros e compare-os. mostrando na tela uma mensagem:
#– O primeiro valor é maior
#– O segundo valor é maior
#– Não existe valor maior, os dois são iguais

n1 = int(input('Primeiro valor '))
n2 = int(input('Segundo valor: '))
if n1 > n2:
    print('O primeiro valor é  o MAIOR! ')
elif n2 > n1:
    print('O segundo valor é o MAIOR! ')
elif n1 == n2:
    print('NAO existe valor maior. Os dois sao iguais. ')