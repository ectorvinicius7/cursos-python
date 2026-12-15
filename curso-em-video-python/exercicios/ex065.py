#Crie um programa que leia vários números inteiros pelo teclado.
#No final da execução, mostre a média entre todos os valores e qual foi o maior e o menor valores lidos.
#O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valo

média = 0
soma = 0
quantidade = 0
maior = 0
menor = 0
resposta  = 'S'
while resposta in 'Ss':
    n1 = int(input('Digite um valor: '))
    soma += n1
    quantidade += 1
    if quantidade == 1:
        maior = menor = n1
    else:
        if n1 > maior:
            maior = n1
        if n1 < menor:
            menor = n1

    resposta = str(input('Quer continuar [S/N] ')).upper().strip()[0]
média = soma / quantidade
print(f'Voce digitou {quantidade} números e a média entre eles é {média}')
print(f'O maior valor foi {maior} e o menor foi {menor} ')
print('Fim')
