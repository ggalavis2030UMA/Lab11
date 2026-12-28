class CuentaBancaria:
    def __init__(self, titular, saldo):
        # self representa al objeto actual y permite guardar sus atributos.
        self.titular = titular
        self.saldo = saldo


# Una clase es el modelo; cada objeto es una instancia con sus propios datos.
cuenta_ana = CuentaBancaria("Ana", 500)
cuenta_luis = CuentaBancaria("Luis", 300)

print("Antes de modificar:")
print(cuenta_ana.titular, cuenta_ana.saldo)
print(cuenta_luis.titular, cuenta_luis.saldo)

cuenta_ana.saldo = 700

print("Después de modificar:")
print(cuenta_ana.titular, cuenta_ana.saldo)
print(cuenta_luis.titular, cuenta_luis.saldo)