nome = ''
while nome.strip() == "":
    nome = input('Digite seu nome: ')

idade = ''
while idade.strip() == "" or not idade.isdigit():
    idade = input('Digite sua idade: ')
quantidade = len(nome.replace(" ", ""))

print(f'Seu nome é {nome}')
print(f'Seu nome invertido é {nome[::-1]}')

if " " in nome:
    print('Seu nome contem espaço.')
else:
    print('Seu nome nao contem espaço.')

print(f'Seu nome tem {quantidade} letras.')
print(f'A primeira letra do seu nome é: {nome[0]}')
print(f'A última letra do seu nome é: {nome[-1]}')