class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            return True
        return False

    def retirar(self, monto):
        if monto > 0 and monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

    def consultar_saldo(self):
        return self.saldo


cuenta = CuentaBancaria("Ana", 500)

resultado_deposito = cuenta.depositar(100)
resultado_retiro = cuenta.retirar(200)
resultado_retiro_invalido = cuenta.retirar(600)

print("Depósito de 100:", resultado_deposito)
print("Retiro de 200:", resultado_retiro)
print("Retiro de 600:", resultado_retiro_invalido)

if not resultado_retiro_invalido:
    print("Intento inválido: no hay saldo suficiente.")

print("Saldo final:", cuenta.consultar_saldo())