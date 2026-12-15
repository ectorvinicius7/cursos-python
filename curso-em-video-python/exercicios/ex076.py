#Exercício Python 076: Crie um programa que tenha uma tupla única com nomes de produtos
#e seus respectivos preços, na sequência.
#No final, mostre uma listagem de preços, organizando os dados em forma tabular.

produtos = ('Lápis', 2,
            'Caderno', 20,
            'Tesoura', 5,
            'Estojo', 12,
            'Compasso', 9.99,
            'Mochila', 230,
            'Canetas', 20,
            'Borracha', 2.20,
            'Lápis', 3)
print('-'*40)
print(f'{"LISTAGEM DE PRODUTOS":^40}')
print('-'*40)
for lista in range(0, len(produtos)):
    if lista % 2 == 0:
        print(f'{produtos[lista]:.<30}',end='')
    else:
        print(f'R${produtos[lista]:>7.2F}')
print('-'*40)