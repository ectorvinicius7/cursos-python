import os

lista = []

while True:
    print('Selecione uma opção: ')
    opção = input('[i]nserir, [a]pagar, [l]istar: [s]sair.')


    if opção == 'i':
        os.system('cls')
        valor = input('valor: ')
        lista.append(valor)

    elif opção == 'a':
        indice_str = input('Escolha o índice para apagar: ')

        try:
            indice = int(indice_str)
            del lista[indice]
        except ValueError:
            print('Por favor, digite números inteiros. ')
        except IndexError:
            print('Índice não existe na lista. ')
        except Exception:
            print('Erro desconhecido ')

    elif opção == 'l':
        os.system('cls')

        if len(lista) == 0:
            print('Nada para listar. ')
        
        for i, valor in enumerate(lista):
            print(i, valor)

    elif opção == 's':
        print('Finalizando o programa. ')
        break