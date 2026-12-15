#Escreva um programa em Python que leia um número inteiro qualquer e
#peça para o usuário escolher qual será a base de conversão:
#1 para binário, 2 para octal e 3 para hexadecimal.

numero = int(input('Escreva um número inteiro qualquer: '))
print('Qual a sua opção? ')
print('''[1] Binário
[2] Octal
[3] hexadecimal''')
opção = int(input('Qual a sua opção? '))
if opção == 1:
    print(f'O numero {numero} em BINÁRIO é {bin(numero)[2:]} ')
elif opção == 2:
    print(f'O numero {numero} em OCTAL é {oct(numero)[2:]} ')
elif opção == 3:
    print(f'o numero {numero} em HEXADECIMAL é {hex(numero)[2:]} ')
else:
    print('Opção invalida. Tente novamente... ')

