#Refaça o DESAFIO 35 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será formado
#– EQUILÁTERO: todos os lados iguais
#– ISÓSCELES: dois lados iguais, um diferente
#– ESCALENO: todos os lados diferentes
a = float(input('Primeiro lado: '))
b = float(input('Segundo lado: '))
c = float(input('Terceiro lado: '))
if (a + b > c) and (a + c > b) and (b + c > a):
    print('Os lados podem formar um triangulo. ')
    if a == b == c:
        print('Equilátero. ')
    elif a == b or a == c or b == c:
        print('Isósceles. ')
    else:
        print('Escaleno ')
else:
    print('Os lados nao podem formar um triangulo. ')