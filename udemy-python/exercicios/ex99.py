# 45473694020 CPF    # CPF CURSO: 74682489070 # 37696055003
import random



cpf = "376.960.550-03".replace('.', '').replace('-', '')
soma_1 = 0
soma_2 = 0
contador_1 = 10
contador_2 = 11

for numero in cpf[:9]:
    soma_1 += int(numero) * contador_1
    contador_1 -= 1

digito_1 = (soma_1 * 10) % 11

if digito_1 > 9:
    digito_1 = 0

for numero in cpf[:10]:
    soma_2 += int(numero) * contador_2
    contador_2 -= 1

digito_2 = (soma_2 * 10) % 11

if digito_2 > 9:
        digito_2 = 0

print(digito_1, digito_2)