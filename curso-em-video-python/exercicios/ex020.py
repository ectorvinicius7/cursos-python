#O mesmo professor do desafio 19 quer sortear a ordem de apresentação de trabalhos dos alunos.
#Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.
import random
primeiro = str(input('Primeiro aluno: '))
segundo = str(input('Segundo aluno'))
terceiro = str(input('Terceiro aluno: '))
quarto = str(input('Quarto aluno '))
lista = [primeiro, segundo, terceiro, quarto]
random.shuffle(lista)
print(f'A ordem de apresentação será {lista}')

