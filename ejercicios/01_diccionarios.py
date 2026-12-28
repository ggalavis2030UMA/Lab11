class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            return True
        return False


cuenta_ana = CuentaBancaria("Ana", 500)
cuenta_luis = CuentaBancaria("Luis", 300)

resultado_valido = cuenta_ana.depositar(100)
resultado_invalido = cuenta_luis.depositar(-50)

print(f"{cuenta_ana.titular}: saldo = {cuenta_ana.saldo} "
      f"(depósito válido: {resultado_valido})")
print(f"{cuenta_luis.titular}: saldo = {cuenta_luis.saldo} "
      f"(depósito inválido: {resultado_invalido})")