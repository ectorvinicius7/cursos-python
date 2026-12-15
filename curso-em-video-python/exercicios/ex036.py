#Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa.
#Pergunte o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
#A prestação mensal não pode exceder 30% do salário ou então o empréstimo será negado.

valor_casa = float(input('Qual o valor da casa que deseja comprar? '))
salario_comprador = float(input('Qual o seu salário? '))
anos_pagar = int(input('Em quantos anos pretende pagar sua casa ?'))
limite = salario_comprador * 0.3
meses = anos_pagar * 12
prestação = valor_casa / meses
print(f'Para comprar um casa no valor de R${valor_casa:.2f} em {anos_pagar} anos, a prestação será de R${prestação:.2f}')
if prestação > limite:
    print(f'Sua prestação excede 30% do seu salário. Seu emprestimo será negado. ')
else:
    print('Emprestimo aprovado. ')
    