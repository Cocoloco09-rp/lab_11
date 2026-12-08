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


# Caso de prueba con saldo inicial de 500
cuenta = CuentaBancaria("Sofía Martínez", 500.0)
print(f"Saldo inicial: {cuenta.consultar_saldo()}")

# 1. depositar(100) -> True, saldo 600.0
op1 = cuenta.depositar(100)
print(f"depositar(100) -> {op1} | Saldo actual: {cuenta.consultar_saldo()}")

# 2. retirar(200) -> True, saldo 400.0
op2 = cuenta.retirar(200)
print(f"retirar(200)   -> {op2} | Saldo actual: {cuenta.consultar_saldo()}")

# 3. retirar(600) -> False, fondos insuficientes, saldo sigue en 400.0
op3 = cuenta.retirar(600)
if not op3:
    print("Error: no se puede retirar 600 porque supera el saldo disponible o el monto es inválido.")
print(f"retirar(600)   -> {op3} | Saldo final: {cuenta.consultar_saldo()}")