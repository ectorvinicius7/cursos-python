#Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento.
antigo = float(input('Qual o seu salário? '))
novo = antigo + (antigo * 15 / 100)
print(f'Seu salario de {antigo:.2f}R$ passa a ser {novo:.2f}R$ com aumento de 15%')
