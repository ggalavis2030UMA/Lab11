class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad if edad >= 0 else 0
        self.carrera = carrera

    def presentarse(self):
        return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}."

    def cumplir_anios(self):
        self.edad += 1

    def es_mayor_de_edad(self):
        return self.edad >= 18


persona_ana = Persona("Ana", 17, "Ingeniería")
persona_luis = Persona("Luis", 20, "Administración")

print(persona_ana.presentarse())
print(persona_luis.presentarse())

print("Ana antes de cumplir años:", persona_ana.es_mayor_de_edad())
persona_ana.cumplir_anios()
print("Ana después de cumplir años:", persona_ana.es_mayor_de_edad())

persona_invalida = Persona("Carlos", -5, "Derecho")
print("Edad negativa corregida:", persona_invalida.edad)