#Faça um programa que leia nome e peso de várias pessoas,guardando tudo em uma lista.
#No final, mostre:
#A) Quantas pessoas foram cadastradas.
#B) Uma listagem com as pessoas mais pesadas.
#C) Uma listagem com as pessoas mais leves.

temporaria = list()
principal = list()
maior_peso = menor_peso = 0
while True:
    temporaria.append(str(input('Nome: ')))
    temporaria.append(float(input('Peso: ')))
    if len(principal) == 0:
        maior_peso = menor_peso = temporaria[1]
    else:
        if temporaria[1] > maior_peso:
            maior_peso = temporaria [1]
        if temporaria[1] < menor_peso:
            menor_peso = temporaria[1]
    principal.append(temporaria[:])
    temporaria.clear()
    resposta = str(input('Quer continuar? [S/N] ')).strip().upper()
    if resposta == 'N':
        break
print(f'Ao todo foram cadastradas {len(principal)} pessoas!' )
print(f'O maior peso foi o de {maior_peso}Kg. Peso de ', end='')
for p in principal:
    if p[1] == maior_peso:
        print(f'[{p[0]}] ',end='')
print()
print(f'O menor peso foi o de {menor_peso}Kg. Peso de ',end='')
for p in principal:
   if p[1] == menor_peso:
        print(f'[{p[0]}] ',end='')
print()