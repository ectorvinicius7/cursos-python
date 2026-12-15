#Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo.
#Calcule e mostre o comprimento da hipotenusa.

from math import hypot
cat_oposto = float(input('Cateto opost: '))
cat_ajda = float(input('Cateto adjacente: '))
hipotenusa = hypot(cat_oposto, cat_ajda)
print(f'{hipotenusa:.2f}')
