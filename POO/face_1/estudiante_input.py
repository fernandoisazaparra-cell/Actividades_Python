class  Estudiante:
     def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

     def mostrar_info(self):
        if self.nota >=3:
          estado = "Aprobado"
        else:
           estado = "Reprobado"
        return f"Nombre:{self.nombre}, nota: {self.nota}, Estado:{estado}"
     
nombre = input("Ingrese un nombre: ")
nota = float(input("Ingresa su nota: "))

 
e1 = Estudiante(nombre, nota)

print(e1.mostrar_info())