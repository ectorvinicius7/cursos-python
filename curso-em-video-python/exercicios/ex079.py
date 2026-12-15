#Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista.
#Caso o número já exista lá dentro, ele não será adicionado.
#No final, serão exibidos todos os valores únicos digitados, em ordem crescente.

valores = list()
while True:
    valor = int(input('Digite um valor: '))
    if valor not in valores:
        valores.append(valor)
    else:
        print('Valoe duplicado... Não irei adicionar! ')
    resp = str(input('Quer continuar? [S/N] '))
    if resp in 'Nn':
        break
valores.sort()
print(f'O valores digitados são: {valores}')