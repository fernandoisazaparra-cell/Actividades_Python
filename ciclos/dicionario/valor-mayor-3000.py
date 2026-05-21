#Mostrar producto caror(>3000)
productos = {
    "Arroz:": 25000,
    "Leche:": 3000,
    "Pan:": 1500,
    "Huevos:": 50000
}

for nombre, precio in productos.items():
    if precio > 3000:
        print(nombre, "es caro COP", precio)