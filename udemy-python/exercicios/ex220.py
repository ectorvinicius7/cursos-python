class Carro:
    def __init__(self, nome):
        self.nome = nome
        self._motor = None
        self._fabricante = None

    @property
    def motor(self):
        return self._motor

    @motor.setter
    def motor(self, valor):
        self._motor = valor

    @property
    def fabricante(self):
        return self._fabricante
    
    @fabricante.setter
    def fabricante(self, valor):
        self._fabricante = valor

        

class motor:
    def __init__(self, nome):
        self.nome = nome

class fabricante:
    def __init__(self, nome):
        self.nome = nome

fusca = Carro('Fusca')
volkswagen = fabricante('Volkswagen')
motor_1_0 = motor('1.0')
fusca.fabricante = volkswagen
fusca.motor = motor_1_0
print(fusca.nome, fusca.fabricante.nome, fusca.motor.nome)

gol = Carro('Gol')
volkswagen = fabricante('Volkswagen')
motor_1_0 = motor('1.0')
gol.fabricante = volkswagen
gol.motor = motor_1_0
print(gol.nome, gol.fabricante.nome, gol.motor.nome)

uno = Carro('Uno')
fiat = fabricante('Fiat')
motor_1_0 = motor('1.0')
uno.fabricante = fiat
uno.motor = motor_1_0
print(uno.nome, uno.fabricante.nome, uno.motor.nome)

focus = Carro('Focus Titanium')
ford = fabricante('Ford')
motor_2_0 = motor('2.0')
focus.fabricante = ford
focus.motor = motor_2_0
print(focus.nome, focus.fabricante.nome, focus.motor.nome)