#contar producto economicos
productos = {
    "Arroz:": 25000,
    "Leche:": 3000,
    "Pan:": 1500,
    "Huevos:": 500
}

contador = 0
for precio in productos.values():
    if precio < 2000:
        contador += 1
print("Producto baratos:", contador)

