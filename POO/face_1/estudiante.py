class Estudiante:
    # se agrega atributos
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

#crea lo objetos
e1 = Estudiante("juan",4.2)
print(e1.nombre)

e2 = Estudiante("fer",3.8)
print("nombre", e2.nombre)
   