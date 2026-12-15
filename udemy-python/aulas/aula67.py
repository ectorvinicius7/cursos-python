print('===== CALCULADORA ===== ')

operacao = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': lambda a, b: a / b
}

def formatar(numero):
    if numero.is_integer():
        return int(numero)
    return round(numero, 2)

while True:
    try:
        n1 = float(input('Digite o primeiro número: '))
        n2 = float(input('Digite o segundo número: '))
        op = input('Digite a operacao que deseja realizar: (+ - * /): ').strip()

        if op not in operacao:
            print('Operacao inválida. ')
            continue

        if op == '/' and n2 == 0:
            print('[ERRO] Não é possível dividir por zero. ')
            continue
        
        resultado = operacao[op](n1, n2)
        print(f'{formatar(n1)} {op} {formatar(n2)} = {formatar(resultado)} ')
        
    except ValueError:
        print('Digite apenas números válidos. ')

    while True:
        resposta = input('Continuar ? (S/N): ').lower()
        if not resposta:
            print('Digite sim ou nao. ')
            continue

        if resposta[0] == 'n':
            print('Encerrando o programa. ')
            exit()
        elif resposta[0] == 's':
            break
        else: 
            print('Digite sim ou nao. ')