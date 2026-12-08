class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad if edad >= 0 else 0
        self.carrera = carrera

    def es_mayor_de_edad(self):
        return self.edad >= 18


def persona_mayor_edad(lista_personas):
    """Extensión opcional: devuelve el objeto Persona de mayor edad o None si la lista está vacía."""
    if len(lista_personas) == 0:
        return None
    mayor = lista_personas[0]
    for persona in lista_personas[1:]:
        if persona.edad > mayor.edad:
            mayor = persona
    return mayor


# Lista con cuatro objetos Persona
personas = [
    Persona("Camila", 19, "Ingeniería"),
    Persona("Mateo", 17, "Diseño"),
    Persona("Lucía", 22, "Ingeniería"),
    Persona("Gabriel", 18, "Economía"),
]

# 1. Imprimir los nombres usando un ciclo
print("Nombres registrados:")
for p in personas:
    print(f"- {p.nombre}")

# 2. Contar mayores de edad
mayores_de_edad = 0
for p in personas:
    if p.es_mayor_de_edad():
        mayores_de_edad += 1
print(f"\nCantidad de mayores de edad: {mayores_de_edad}")

# 3. Filtrar por carrera
carrera_objetivo = "Ingeniería"
filtradas = [p for p in personas if p.carrera == carrera_objetivo]
print(f"Estudiantes de {carrera_objetivo}: {[p.nombre for p in filtradas]}")

# 4. Calcular promedio de edad evitando división entre cero
if len(personas) > 0:
    promedio_edad = sum(p.edad for p in personas) / len(personas)
    print(f"Promedio de edad: {promedio_edad:.2f} años")
else:
    print("La lista está vacía; no se puede calcular el promedio.")

# 5. Extensión opcional: persona de mayor edad
mayor = persona_mayor_edad(personas)
if mayor is not None:
    print(f"Persona de mayor edad: {mayor.nombre} ({mayor.edad} años)")