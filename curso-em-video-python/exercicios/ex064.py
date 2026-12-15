#Crie um programa que leia vários números inteiros pelo teclado.
#O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada.
#No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o flag)


n1 = int(input('Digite o valor: [999 para parar] '))
contador = 0
soma = 0
while n1 != 999:
    soma += 1
    contador += 1
    n1 = int(input('Digite o valor: [999 para parar] '))
print(f'Voce digitou {contador} números. ')
print(f'A soma entre eles é {soma}')
