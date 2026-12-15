
#def par_impar(n):
#    if n % 2 == 0:
#        return f'{n} é par.'
#    return f'{n} é ímpar.'
#print(par_impar(10))
#print(par_impar(11))



#def multiplicar(*args):
#    total = 1
#    for numero in args:
#        total *= numero
#    return total
#multiplicacao = multiplicar(1,2,3,4,5)
#print(multiplicacao)
                

def par_impar(numero):
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"

n = int(input("Digite um número: "))

resultado = par_impar(n)

print(f"O número {n} é {resultado}.") 