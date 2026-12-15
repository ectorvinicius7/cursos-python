nome = str(input('Qual o seu nome? '))
altura = float(input('Qual a sua altura? '))
peso = (float(input('Qual o seu peso? ')))
imc = peso / (altura * altura)
print(f'{nome} tem {altura:.2f} de altura ')
print(f'Pesa {peso} quilos e seu IMC é {imc:.2f}')


