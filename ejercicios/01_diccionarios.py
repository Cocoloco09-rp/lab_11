# Representación de dos cuentas usando diccionarios
cuenta_1 = {"titular": "Ana Pérez", "saldo": 300.0}
cuenta_2 = {"titular": "Luis Gómez", "saldo": 150.0}


def depositar(cuenta, monto):
    """Agrega monto al saldo de la cuenta solo si es mayor que cero."""
    if monto > 0:
        cuenta["saldo"] += monto
        return True
    return False


# Depósito válido a la primera cuenta
resultado_1 = depositar(cuenta_1, 100.0)
print(f"Depósito en cuenta 1 exitoso: {resultado_1}")

# Depósito inválido (monto negativo) a la segunda cuenta
resultado_2 = depositar(cuenta_2, -50.0)
print(f"Depósito en cuenta 2 exitoso: {resultado_2}")

# Comprobación de saldos
print(f"Saldo final de {cuenta_1['titular']}: {cuenta_1['saldo']}")
print(f"Saldo final de {cuenta_2['titular']}: {cuenta_2['saldo']}")