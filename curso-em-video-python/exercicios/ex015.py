#Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado
#e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar,
#sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.
km_rodados = float(input('Quantos KM percorridos com o veiculo? '))
dias_alugados = int(input('Quanto dias alugados? '))
valor_pagar = (dias_alugados * 60) + 0.15 * km_rodados
print(f'O total a pagar é de {valor_pagar:.2f}')
