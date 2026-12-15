#Escreva um programa que leia a velocidade de um carro.
#Se ele ultrapassar 80Km/h, mostre uma mensagem dizendo que ele foi multado.
#A multa vai custar R$7,00 por cada Km acima do limite.

velocidade = int(input('Qual a velocidade do carro: '))
multa = (velocidade - 80) * 7
if velocidade > 80:
    print('Voce ultrapassou o limite de velocidade. Será multado! ')
    print(f'Voce terá q pagar um valor de  {multa}R$')
else: print('Tenha um bom dia, dirija com cuidado! ')