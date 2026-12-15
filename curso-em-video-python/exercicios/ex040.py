#Crie um programa que leia duas notas de um aluno e calcule sua média,
#mostrando uma mensagem no final, de acordo com a média atingida
#– Média abaixo de 5.0: REPROVADO
#– Média entre 5.0 e 6.9: RECUPERAÇÃO
#– Média 7.0 ou superior: APROVADO

n1 = float(input('Primeira nota: '))
n2 = float(input('Segunda nota: '))
média = (n1 + n2) / 2
if média < 5:
    print(f'Com as notas {n1:.1f} e {n2:.1f}, sua média foi {média:.1f}. Voce foi reprovado. ')
elif média >= 5 and média < 7:
    print(f'Com as notas {n1:.1} e {n2:.1f}, sua média foi {média:.1f}. Voce esta de recuperação. ')
else:
    print(f'Com as notas {n1:.1f} e {n2:.1f}, sua média foi {média:.1f}. Voce foi aprovado. PARABÉNS!!! ')