#Crie um programa que vai ler vários números e colocar em uma lista.
#Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente.
#Ao final, mostre o conteúdo das três listas geradas.

numeros = list()
par = list()
impar = list()
while True:
    valores = int(input('Digite um valor: '))
    numeros.append(valores)
    resp = str(input('Quer continuar? [S/N] '))
    if resp in 'Nn':
        break
for i, v in enumerate(numeros):
    if v % 2 == 0:
        par.append(v)
    else:
        impar.append(v)
print(f'A lista completa é: {numeros}')
print(f'Os valores impar são: {impar}')
print(f'Os valores par são: {par}')

