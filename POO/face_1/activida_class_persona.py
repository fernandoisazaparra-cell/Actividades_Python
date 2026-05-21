class persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def Mostrar(self):
        return f'Nombre: {self.nombre}, Edad: {self.edad}'
# e1 = persona("hernan, 20)
# print(e1.nombre)

e2 = persona("samuel", 16)
print(e2.Mostrar())