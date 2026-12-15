#Faça um programa que leia um ano qualquer e mostre se ele é bissexto.
from calendar import isleap
from datetime import date
ano = int(input('Digite um ano para saber se é bisexto: '))
if ano == 0:
    ano = date.today().year
if isleap(ano):
    print(f'{ano} é bisexto. ')
else:
    print(f'{ano} Nao é bisexto. ')
