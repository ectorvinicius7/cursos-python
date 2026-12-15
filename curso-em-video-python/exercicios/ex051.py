#Desenvolva um programa que leia o primeiro termo e a razão de uma PA.
#No final, mostre os 10 primeiros termos dessa progressão.

primeiro_termo = int(input('Primeiro termo: '))
razao = int(input('Razão'))
décimo = primeiro_termo + (10 - 1) * razao
for c in range(primeiro_termo, décimo + razao, razao):
    print(f'{c} ')
print('ACABOU. ') 