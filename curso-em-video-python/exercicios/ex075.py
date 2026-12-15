#Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:
#A) Quantas vezes apareceu o valor 9.
#B) Em que posição foi digitado o primeiro valor 3.
#C) Quais foram os números pares.

valores = tuple(int(input(f"Digite o {i+1}º valor: ")) for i in range(4))
print(f'Voce voce digitou os valores {valores}')
print(f'O valor 9 apareceu {valores.count(9)} vezes')
if  3 in valores:
    print(f'O valor 3 apareceu na {valores.index(3)+1}ª posição ')
else:
    print('Não  foi digitado nenhum número 3. ')
print('Os valores pares digitados foram: ', end='')
for pares in valores:
    if pares % 2 == 0:
        print(pares, end=' ')

