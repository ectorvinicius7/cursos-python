# Função para calcular o total de minutos trabalhados no dia
def calcular_minutos(horas, minutos):
    return horas * 60 + minutos


# Função principal
def calcular_salario_semanal():
    # Lista com os dias da semana
    dias_da_semana = [
        "Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira",
        "Sexta-feira", "Sábado", "Domingo"
    ]

    # Pergunta o valor da hora de trabalho
    while True:
        try:
            valor_por_hora = float(input("Qual o valor da sua hora de trabalho? R$: "))
            if valor_por_hora <= 0:
                print("O valor da hora deve ser maior que zero. Tente novamente.")
            else:
                break
        except ValueError:
            print("Erro: Por favor, insira um número válido para o valor da hora.")

    # Inicializa a variável para o total de minutos trabalhados
    total_minutos_trabalhados = 0

    # Pergunta os horários trabalhados para cada dia da semana
    for dia in dias_da_semana:
        print(f"\n=== {dia} ===")
        try:
            # Pergunta as horas e minutos trabalhados no dia
            horas = int(input(f"Quantas horas você trabalhou no {dia}? "))
            minutos = int(input(f"Quantos minutos você trabalhou no {dia}? "))

            if horas < 0 or minutos < 0 or minutos >= 60:
                print(
                    "Erro: Horas ou minutos inválidos. Horas devem ser maiores que 0 e minutos devem ser entre 0 e 59.")
                continue

            # Calcula o total de minutos trabalhados
            total_minutos_trabalhados += calcular_minutos(horas, minutos)
        except ValueError:
            print("Erro: Por favor, insira números válidos para horas e minutos.")

    # Calcula o valor total a receber
    total_horas_trabalhadas = total_minutos_trabalhados / 60
    salario_total = total_horas_trabalhadas * valor_por_hora

    # Exibe o resultado
    print(f"\nTotal de horas trabalhadas na semana: {total_horas_trabalhadas:.2f} horas.")
    print(f"Salário total: R$ {salario_total:.2f}")


# Chama a função para calcular o salário
calcular_salario_semanal()
