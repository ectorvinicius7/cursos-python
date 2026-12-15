
perguntas = [
    {
        'Pergunta': 'Quanto é 2+2?',
        'Opções': ['1', '3', '4', '5'],
        'Resposta': '4',
    },
    {
        'Pergunta': 'Quanto é 5*5?',
        'Opções': ['25', '55', '10', '51'],
        'Resposta': '25',
    },
    {
        'Pergunta': 'Quanto é 10/2?',
        'Opções': ['4', '5', '2', '1'],
        'Resposta': '5',
    }, 
]

quantidade_acertos = 0

for pergunta in perguntas:
    print('pergunta:', pergunta['Pergunta'])
    print()

    opcoes = pergunta['Opções']
    for i, opcao in enumerate(pergunta['Opções']):
        print(f'{i}), {opcao}')
    print()

    escolha = input("Escolha uma opção: ")

    acertou = False
    quantidade_opcoes = len(opcoes)

    if escolha.isdigit():
        escolha = int(escolha)

    if escolha >= 0 and escolha < quantidade_opcoes:
        if opcoes[escolha] == pergunta['Resposta']:
            acertou = True

    print()

    if acertou:
        print('Você acertou!')
        quantidade_acertos += 1
    else:
        print('Voçê errou')

    print()

print(f'Você acertou {quantidade_acertos} de {len(perguntas)} perguntas.')