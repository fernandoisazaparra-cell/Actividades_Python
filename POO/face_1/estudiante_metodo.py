class Estudiante:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def mostrar_info(self):
        if self.nota >=3:
          estado = "Aprobado"
        else:
           estado = "Reprobado"
        return f"Nombre:{self.nombre}, nota: {self.nota}, Estado:{estado}"

 
e1 = Estudiante("leidy", 3.5)

print(e1.mostrar_info())