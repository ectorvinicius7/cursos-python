#Exercício Python 077: Crie um programa que tenha uma tupla com várias palavras (não usar acentos).
#Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais.

palavras = ('Portugues', 'Matematica', 'Geografia', 'Historia', 'Ciencias',
            'Alfabeto', 'Jamaica', 'Onibus', 'Bicicleta', 'Carro', 'Moto',
            'Jabuticaba', 'Pneu', 'Vandalismo', 'Proparoxitona', 'Python')
for vogal in palavras:
        print(f'\nNa palavra {vogal.upper()} temos as vogais: ',end='')
        for letras in vogal:
            if letras.lower() in 'aeiou':
                print(letras,end=' ')
