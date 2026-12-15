import json

CAMINHO_ARQUIVO = 'aula208_a.json'

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

p1 = Pessoa('João', 33)
p2 = Pessoa('Maria', 21)
p3 = Pessoa('Pedro', 11)
bd = [vars(p1), vars(p2), vars(p3)]

def fazer_dump():
    with open(CAMINHO_ARQUIVO, 'w') as arquivo:
        print('Fazendo dump do arquivo JSON...')
        json.dump(bd, arquivo, ensure_ascii=False, indent=2)

print(__name__)