#Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas.
#No final do programa, mostre: a média de idade do grupo,
#qual é o nome do homem mais velho e quantas mulheres têm menos de 20 anos.

tot_mulher20 = 0
soma_idade = 0
média_idade = 0
maior_idade_homem = 0
mais_velho = 0
for p in range(1, 5):
    print(f'---- {p}ª PESSOA ---- ')
    nome = str(input('Nome: ')).strip()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo: [M/F] ')).strip()
    soma_idade += idade
    if p == 1 and sexo in 'Mm':
        maior_idade_homem = idade
        mais_velho = nome
    if sexo in 'Mm' and idade > maior_idade_homem:
        maior_idade_homem = idade
        mais_velho = nome
    if sexo in 'Ff' and idade < 20:
        tot_mulher20 += 1
média_idade = soma_idade / 4
print(f'A média de idade é {média_idade} ')
print(f'O homem mais velho tem {maior_idade_homem} e se chama {mais_velho} ')
print(f'Ao todo sao {tot_mulher20} mulheres com menos de 20 anos. ')