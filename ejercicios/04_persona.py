class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        if edad < 0:
            print(f"Aviso: edad negativa ({edad}) para {nombre}. Se asignará 0.")
            self.edad = 0
        else:
            self.edad = edad
        self.carrera = carrera

    def presentarse(self):
        return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}."

    def cumplir_anios(self):
        self.edad += 1

    def es_mayor_de_edad(self):
        return self.edad >= 18


# Dos personas de distintas carreras
persona_1 = Persona("Diego Torres", 17, "Ingeniería en Sistemas")
persona_2 = Persona("Valeria Castro", 20, "Arquitectura")

print(persona_1.presentarse())
print(persona_2.presentarse())

# Prueba de transición de 17 a 18 años
print(f"\nAntes de cumplir años -> {persona_1.nombre} ({persona_1.edad}): ¿mayor de edad? {persona_1.es_mayor_de_edad()}")
persona_1.cumplir_anios()
print(f"Después de cumplir años -> {persona_1.nombre} ({persona_1.edad}): ¿mayor de edad? {persona_1.es_mayor_de_edad()}")

# Prueba de validación con edad negativa
print("\nPrueba con edad negativa:")
persona_invalida = Persona("Andrés Silva", -5, "Derecho")
print(persona_invalida.presentarse())