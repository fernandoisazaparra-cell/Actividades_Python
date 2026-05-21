#crear una lista con precios con IVA
precios = [2500,1000,3000,5000]

precios_con_iva = []

for precio in precios:
    impuesto = precio + (precio * 0.19)
    precios_con_iva.append(impuesto)
print("precio con IVA:", precios_con_iva)