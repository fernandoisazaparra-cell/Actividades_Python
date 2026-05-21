from src.estadisticas import (
    calcular_promedio,
    validar_lista,
    promedio_diccionario,
    contar_aprobados,
    clasificar_notas
)

datos = [10,15,20,25,30]
datos1 = []

ArrayValido = validar_lista(datos1)

notas = {
    "juan": 3.3,
    "Ana": 4.3,
    "pedro":4.6,
    "Laura": 3.9
}

# if ArrayValido:
#     resultado = calcular_promedio(datos1)
#     print("El promedio de la lista es:" ,resultado)
# else:
#     print("Los datos ingresados en el arrya no es valid")

# Hola = promedio_diccionario(notas)
# print(Hola)

# print(contar_aprobados(diccionario=notas, nota_minima=4))

print(clasificar_notas(notas))