#Exercício Python 72: Crie um programa que tenha uma dupla totalmente preenchida com uma contagem por extenso, de zero até vinte.
#Seu programa deverá ler um número pelo teclado (entre 0 e 20) e mostrá-lo por extenso.

numero_por_extenso = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco',
                      'seis', 'sete', 'oito', 'nove', 'dez', 'onde', 'doze'
                      'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete',
                      'dezoite', 'dezenove', 'vinte')
while True:
    numero = int(input('Digite um número entre 0 e 20: '))
    if 0 <= numero <= 20:
        break
    print('Tente novamente... ')
print(f'Voce digitou o número {numero_por_extenso[numero]}')
