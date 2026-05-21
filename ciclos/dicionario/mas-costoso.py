productos = {
    "Arroz:": 25000,
    "Leche:": 3000,
    "Pan:": 1500,
    "Huevos:": 50000
}

# mayor = 0
# productos_mayor = ""

# for nombre, precio in productos.items():
#     if precio > mayor:
#        mayor = precio
#        productos_mayor = nombre

# print("Producto mas costoso:", nombre,"-", mayor)

precios = list(productos.values())
mayor = precios[0]
productos_mayor = ""
for nombre, precio in productos.items():
    if precio > mayor:
        mayor = precio
        productos_mayor = nombre

print("Producto mas costoso:", nombre,"-", mayor)
