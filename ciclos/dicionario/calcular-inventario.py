productos = {
    "Arroz:": 25000,
    "Leche:": 3000,
    "Pan:": 1500,
    "Huevos:": 50000
}
 
total = 0 

for precio in productos.values():
    total += precio
print("Total inventario:", total)
