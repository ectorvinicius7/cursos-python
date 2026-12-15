#A Confederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um atleta e mostre sua categoria,
#de acordo com a idade:
#– Até 9 anos: MIRIM
#– Até 14 anos: INFANTIL
#– Até 19 anos: JÚNIOR
#– Até 25 anos: SÊNIOR
#– Acima de 25 anos: MASTER

from datetime import date
nascimento = int(input('Qual o ano de seu nascimento? '))
ano_atual = date.today().year
idade = ano_atual - nascimento
if idade <= 9:
    print(f'Voce tem {idade} anos, sua categoria é MIRIM. ')
elif idade > 9 and idade < 15:
    print(f'Voce tem {idade} anos, sua categoria é INFANTIL. ')
elif idade > 14 and idade < 20:
    print(f'Voce tem {idade} anos, sua categoria é JÚNIOR. ')
elif idade > 19 and idade < 26:
    print(f'Voce tem {idade} anos, sua categoria é SÊNIOR. ')
else:
    print(f'Voce tem {idade} anos, sua categoria é MASTER. ')