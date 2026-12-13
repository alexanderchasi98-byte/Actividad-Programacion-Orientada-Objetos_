# Programa: Sistema de gestion de mascotas
# Asignatura: Programacion Orientada a Objetos

# Definicion de la clase
class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion
    def presentar_mascota(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Metodo para aumentar la edad
    def cumplir_anios(self):
        self.edad += 1
        print(self.nombre, "ha cumplido un año mas.")


# Creacion de los objetos
mascota1 = Mascota("Rocky", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)


# Mostrar informacion de las mascotas
print("===== SISTEMA DE GESTION DE MASCOTAS =====")

print("\nPrimera mascota:")
mascota1.presentar_mascota()

print("\nSegunda mascota:")
mascota2.presentar_mascota()


# Actualizar la edad de las mascotas
print("\n===== ACTUALIZACION DE EDAD =====")

mascota1.cumplir_anios()
mascota2.cumplir_anios()


# Mostrar informacion actualizada
print("\n===== DATOS ACTUALIZADOS =====")

print("\nMascota 1:")
mascota1.presentar_mascota()

print("\nMascota 2:")
mascota2.presentar_mascota()