#Faça um programa que leia uma frase pelo teclado e mostre quantas vezes aparece a letra “A”,
#em que posição ela aparece a primeira vez e em que posição ela aparece a última vez.

frase = str(input('Digite uma frase. ')).strip().upper()
print(f'A letra (A) aparece {frase} vezes na frase. ')
print(f'A letra (A) aparece pela primeira vez na posição {frase.count('A')}')
print(f'A letra A aparece pela primeira vez na poseção {frase.find('A')+1}.')
print(f'A letra A aparece pela ultima vez na posiçao {frase.rfind('A')+1}. ')

