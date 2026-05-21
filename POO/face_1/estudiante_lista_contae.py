class  Estudiante:
     contadorAprobados = 0
     contadorNoAprobado = 0
     def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota
    
        if self.nota >= 3:
           Estudiante.contadorAprobados += 1
        else:
           Estudiante.contadorNoAprobado +=1

     def mostrar_info(self):
        if self.nota >=3:
          estado = "Aprobado"
        else:
           estado = "Reprobado"
        return f"Nombre:{self.nombre}, nota: {self.nota}, Estado:{estado}"
     

estudent =[]

for i in range(3):
   print(f"\nRegistro del estudiante{i+1}")
   nombre = input("Nombre:")
   nota = float(input("Nota:"))

   while True:
    nota = float(input("Ingresa la nota (0 - 5):"))
    if nota >= 0 and nota <=5:
       break
    else:
       print("Nota no validad")

   e = Estudiante(nombre, nota)
   estudent.append(e)

print("\nLista de estudiante")
for est in estudent:
   print(est.mostrar_info())

print("\n---Resumen---")
print("Aprobados:", Estudiante.contadorAprobados)
print("Reprobado:", Estudiante.contadorNoAprobado)