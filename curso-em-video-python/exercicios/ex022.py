#Exercício Python 22: Crie um programa que leia o nome completo de uma pessoa e mostre:
#O nome com todas as letras maiúsculas e minúsculas.
#Quantas letras ao todo sem considerar os espaços.
#Quantas letras tem o primeiro nome.

nome = str(input('Digite seu nome completo: ')).upper().strip()
totletras = (len(nome))
primeiro_nome = nome.split()[0]
print(f'Seu nome maisculo é {nome}')
print(f'Seu nome tem {totletras} letras. ')
print('Seu primeiro nome tem {} letras.'.format(nome.find(' ')))
