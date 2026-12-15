#Faça um programa que leia o ano de nascimento de um jovem e informe,
#de acordo com a sua idade, se ele ainda vai se alistar ao serviço militar,
#se é a hora exata de se alistar ou se já passou do tempo do alistamento.
#Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.
from datetime import date
ano_atual = date.today().year
ano_nascimento = int(input('Qual o ano de seu nascimento? '))
idade = ano_atual - ano_nascimento
print(f'Quem nasceu em {ano_nascimento} tem {idade} em {ano_atual}. ')
if idade == 18:
    print('Esta no tempo do alistamento militar. ')
elif idade < 18:
    saldo = idade - 18
    print(f'Faltam {saldo} anos para o alistamento. ')
elif idade > 18:
    saldo = idade - 18
    print(f'Voce ja deveria ter se alistado há {saldo} anos. ')



