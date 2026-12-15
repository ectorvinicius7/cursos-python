valor = input('Digite um número: ')

if valor.isdigit():
    valor_int = int(valor)
    par_impar = valor_int % 2 == 0
    par_impar_texto = 'Ímpar'

    if par_impar:
        par_impar_texto = 'Par'
    
    print(f'O número {valor_int} é {par_impar_texto}')
else:
    print('Voce nao digitou um número inteiro')