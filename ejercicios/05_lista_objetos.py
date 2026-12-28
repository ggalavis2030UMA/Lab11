class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def es_mayor_de_edad(self):
        return self.edad >= 18


personas = [
    Persona("Ana", 17, "Ingeniería"),
    Persona("Luis", 20, "Administración"),
    Persona("María", 18, "Ingeniería"),
    Persona("Carlos", 16, "Derecho"),
]

mayores = 0
for persona in personas:
    print(persona.nombre)
    if persona.es_mayor_de_edad():
        mayores += 1

print("Cantidad de mayores de edad:", mayores)

carrera_buscada = "Ingeniería"
filtradas = [persona for persona in personas
             if persona.carrera == carrera_buscada]
print("Personas de", carrera_buscada + ":",
      [persona.nombre for persona in filtradas])

if len(personas) > 0:
    promedio = sum(persona.edad for persona in personas) / len(personas)
else:
    promedio = 0

print("Promedio de edad:", promedio)