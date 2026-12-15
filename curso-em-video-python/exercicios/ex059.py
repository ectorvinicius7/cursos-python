#Exercício Python 059: Crie um programa que leia dois valores e mostre um menu na tela:
#[ 1 ] somar
#[ 2 ] multiplicar
#[ 3 ] maior
#[ 4 ] novos números
#[ 5 ] sair do programa
#Seu programa deverá realizar a operação solicitada em cada caso.

n1 = int(input('Primeiro valor: '))
n2 = int(input('Segundo valor: '))
opção = 0
while opção != 5:
    print('''    [1] Somar.
    [2] Multiplicar.
    [3] Maior.
    [4] Novos números.
    [5] Sair do programa.''')
    opção = int(input('Qual a sua opção? '))
    if opção == 1:
        resultado = n1 + n2
        print(f'A soma entre {n1} + {n2} = {resultado} ')
    elif opção == 2:
        resultado = n1 * n2
        print(f'A multiplicação entre {n1} x {n2} = {resultado}')
    elif opção == 3:
        if n1 > n2:
            print(f'{n1} é o maior valor. ')
        else:
            print(f'{n2} é o maior valor. ')
    elif opção == 4:
        n1 = int(input('Primeiro valor. '))
        n2 = int(input('Segundo valor. '))
    elif opção == 5:
        print('Finalizando o programa... Volte sempre! ')
