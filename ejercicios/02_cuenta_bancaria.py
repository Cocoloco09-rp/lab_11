class CuentaBancaria:
    # Una CLASE es el molde o plano que define qué atributos y comportamientos
    # tendrán los objetos. Una INSTANCIA (u objeto) es cada copia concreta
    # creada a partir de esa clase con sus propios datos en memoria.
    def __init__(self, titular, saldo):
        # 'self' hace referencia a la instancia específica que se está creando
        # o utilizando en ese momento, permitiendo guardar sus propios atributos.
        self.titular = titular
        self.saldo = saldo


# Creación de dos objetos independientes con datos distintos
cuenta_a = CuentaBancaria("María López", 500.0)
cuenta_b = CuentaBancaria("Carlos Ruiz", 250.0)

print("Estado inicial:")
print(f"Cuenta A -> Titular: {cuenta_a.titular}, Saldo: {cuenta_a.saldo}")
print(f"Cuenta B -> Titular: {cuenta_b.titular}, Saldo: {cuenta_b.saldo}")

# Modificación directa del saldo de una sola instancia
cuenta_a.saldo = 800.0

print("\nDespués de modificar el saldo de Cuenta A:")
print(f"Cuenta A -> Titular: {cuenta_a.titular}, Saldo: {cuenta_a.saldo}")
print(f"Cuenta B -> Titular: {cuenta_b.titular}, Saldo: {cuenta_b.saldo}")