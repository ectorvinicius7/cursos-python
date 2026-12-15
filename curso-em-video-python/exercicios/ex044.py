# Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal
# e condição de pagamento:
#– à vista dinheiro/cheque: 10% de desconto
#– à vista no cartão: 5% de desconto
#– em até 2x no cartão: preço formal
#– 3x ou mais no cartão: 20% de juros


valor = float(input('Qual o valor do produto? '))
print('-=' *24)
print('''Qual a forma de pagamento?
[1] À vista no dinheiro/cheque, 10% de desconto.
[2] À vista no cartão, 5% de desconto. 
[3] Em até 2x no cartao: preço formal! 
[4] 3x ou mais no cartão: 20% de juros''')
print('-=' *24)
opção = int(input('Qual a sua opção? '))
if opção == 1:
    valor_final = valor - (valor * 10 / 100)
    print(f'O produto custara {valor_final:.2f} com 10% de desconto. ')
elif opção == 2:
    valor_final = valor - (valor * 5 / 100)
    print(f'O produto custara {valor_final:.2f} com 5% de desconto. ')
elif opção == 3:
    valor_final = valor
    parcela = valor_final / 2
    print(f'Sua compra será parcelada em 2x de {parcela}')
    print(f'Seu produto custará {valor:.2f} no final. ')
elif opção == 4:
    total = valor + (valor * 20 / 100)
    totparc = int(input('Quantas parcelas? '))
    parcela = total / totparc
    print(f'Sua compra de {valor:.2f} será parcelada em {totparc}x de R${parcela:.2f} com juros. ')
else:
    total = valor
    print('Opção inválida de pagamento. Tente novamente! ')
    