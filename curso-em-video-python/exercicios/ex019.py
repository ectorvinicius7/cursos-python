#Um professor quer sortear um dos seus quatro alunos para apagar o quadro.
#Faça um programa que ajude ele, lendo o nome dos alunos e escrevendo na tela o nome do aluno escolhido
import random
primeiro = str(input('Primeiro aluno: '))
segundo = str(input('Segundo aluno '))
terceiro = str(input('Terceiro aluno: '))
quarto = str(input('Quarto aluno: '))
lista = [primeiro, segundo, terceiro, quarto]
ordem = random.choice(lista)
print(f'O aluno sorteado foi {ordem}. ')
