#Exercício Python 70: Crie um programa que leia o nome e o preço de vários produtos.
#O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:
#A) qual é o total gasto na compra.
#B) quantos produtos custam mais de R$1000.
#C) qual é o nome do produto mais barato.

gastotot = 0
mais_mil = 0
mais_barato = 0
menor_preco = 0
cont = 0
barato = ' '
while  True:
    produto = str(input('Qual o nome do produto? '))
    valor = int(input('Qual o valor do produto? R$ '))
    cont += 1
    gastotot += valor
    if valor > 1000:
        mais_mil += 1
        if cont == 1:
            menor_preco = valor
            barato = produto
    else:
        if cont == 1:
            menor_preco = valor
            barato = produto
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if resp == 'N':
        break
print('-='*10)
print('[RESUMO DAS COMPRAS]')
print('-='*10)
print(f'Foi gasto um total de  R${gastotot} nas compras. ')
print(f'Na sua compra teve {mais_mil} produtos a cima de 1.000,00R$ ')
print(f'O produto mais barato foi {barato} que custa R${menor_preco:.2f}')
print('-=' *10)
print('FIM')
