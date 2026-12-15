#Faça um programa que leia 5 valores numéricos e guarde-os em uma lista.
#No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.

valores = list()
maior = 0
menor = 0
for valor in range(0,5):
    valores.append(int(input(f'Digite um valor para a posição {valor}: ')))
    if valor == 0:
        maior = menor = valores[valor]
    else:
        if valores[valor] > maior:
            maior = valores[valor]
        if valores[valor] < menor:
            menor = valores[valor]
print(f'Voce digitou os valores {valores} ')
print(f'O maior valor digitado foi {maior} nas posiçoes ',end='')
for i, v in enumerate(valores):
    if v == maior:
         print(f'{i}... ', end='')
print()
print(f'O menor valor digitado foi {menor} nas posiçoes' ,end='')
for i, v in enumerate(valores):
    if v == menor:
        print(f'{i}...',end='')
print()

