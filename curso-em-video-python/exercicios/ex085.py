#Crie um programa onde o usuário possa digitar sete valores numéricos
#e cadastre-os em uma lista única que mantenha separados os valores pares e ímpares.
#No final, mostre os valores pares e ímpares em ordem crescente.

par_impar = list([[], []])
for c in range(1, 8):
    valor = (int(input(f'Digite o {c}º um valor: ')))
    if valor % 2 == 0:
        par_impar[0].append(valor)
    else:
        par_impar[1].append(valor)
par_impar[0].sort()
par_impar[1].sort()
print(f'Os valores pares são: {par_impar[0]} ')
print(f'Os valores ímpares são: {par_impar[1]} ')



