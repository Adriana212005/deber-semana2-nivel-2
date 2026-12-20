class mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre        
        self.especie = especie
        self.edad = edad
    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad}")
    def cumplir_años(self):
        self.edad += 1                  
        print(f"{self.nombre} ha cumplido años y ahora tiene {self.edad} años.")
mascota1 = mascota("gordo", "perro", 4)
mascota2 = mascota("kira", "conejo", 2)
print("informacion de la mascota 1:")
mascota1.mostrar_info()
print("informacion de la mascota 2:")
mascota2.mostrar_info()