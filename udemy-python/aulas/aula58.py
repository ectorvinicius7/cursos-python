nome = input('Digite seu nome: ')
tamamho_nome = len(nome)

if tamamho_nome > 1:
    if tamamho_nome <= 4:
        print('Seu nome é muito curto.')
    elif tamamho_nome >= 5 and tamamho_nome <= 6:
        print('Seu nome é normal.')
    else:
        print('Seu nome é grande.')

else:
    print('Por favor, digite mais de uma letra')