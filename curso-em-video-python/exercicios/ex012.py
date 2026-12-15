#Faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.
preço = float(input('Qual o valor do produto? '))
desconto = preço - (preço * 5 / 100)
print(f'Seu produto que custava {preço:.2f} com desconto de 5% fica {desconto:.2f} ')