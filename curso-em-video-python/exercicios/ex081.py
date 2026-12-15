#Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, mostre:
#A) Quantos números foram digitados.
#B) A lista de valores, ordenada de forma decrescente.
#C) Se o valor 5 foi digitado e está ou não na lista.

numeros = list()
while True:
    valor = int(input('Digite um valor: '))
    if valor not in numeros:
        numeros.append(valor)
    resp = str(input('Quer continuar? [S/N] '))
    if resp in 'Nn':
        break
print(f'Ao todo foram digitados {len(numeros)} elementos. ')
numeros.sort()
print(f'Os valores em ordem decrescente são: {numeros} ')
if 5 in numeros:
    print('O número 5 está na lista! ')
else:
    print('O número 5 não esta na lista. ')