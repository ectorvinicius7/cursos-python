#Aprimore o desafio anterior, mostrando no final:
#A) A soma de todos os valores pares digitados.
#B) A soma dos valores da terceira coluna.
#C) O maior valor da segunda linha.
matriz = [[0, 0, 0], [0, 0, 0],[0, 0, 0]]
soma_pares = 0
soma_coluna_3 = 0

for linha in range(0, 3):
    for coluna in range(0, 3):
        valor = int(input(f'Digite um valor para: {linha}, {coluna} '))
        matriz[linha][coluna] = valor
        if valor % 2 == 0:
            soma_pares += valor
for linha in range(0, 3):
    soma_coluna_3 += matriz [linha][2]
for linha in range(0, 3):
    for coluna in range(0, 3):
        print(f'[{matriz [linha] [coluna]:^5}]',end='')
    print()
print(f'A soma dos valores pares é {soma_pares} ')
print(f'A soma dos valores na terceira coluna é {soma_coluna_3}')
print(f'O maior valor da segunda linha é {max(matriz[1])}')

