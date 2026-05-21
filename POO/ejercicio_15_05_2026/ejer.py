class Producto:
    def __init__(self, codigo, nombre, precio, cantidad, categoria):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.categoria = categoria


class Inventario:
    def __init__(self):
        self.lista_productos = []

    def registrar_producto(self):
        codigo = input("Código: ")
        nombre = input("Nombre: ")
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))
        categoria = input("Categoría: ")

        if precio < 0 or cantidad < 0:
            print("Error: valores negativos no permitidos")
            return

        for p in self.lista_productos:
            if p.codigo == codigo:
                print("Error: código repetido")
                return

        producto = Producto(codigo, nombre, precio, cantidad, categoria)
        self.lista_productos.append(producto)
        print("Producto agregado")

    def mostrar_productos(self):
        for p in self.lista_productos:
            print(p.codigo, p.nombre, p.precio, p.cantidad, p.categoria)

    def buscar_producto(self):
        codigo = input("Ingrese código a buscar: ")
        for p in self.lista_productos:
            if p.codigo == codigo:
                print(p.codigo, p.nombre, p.precio, p.cantidad, p.categoria)
                return
        print("No encontrado")

    def actualizar_producto(self):
        codigo = input("Código del producto: ")
        for p in self.lista_productos:
            if p.codigo == codigo:
                p.precio = float(input("Nuevo precio: "))
                p.cantidad = int(input("Nueva cantidad: "))
                p.categoria = input("Nueva categoría: ")
                print("Actualizado")
                return
        print("No encontrado")

    def eliminar_producto(self):
        codigo = input("Código a eliminar: ")
        for p in self.lista_productos:
            if p.codigo == codigo:
                self.lista_productos.remove(p)
                print("Eliminado")
                return

    def calcular_total(self):
        total = 0
        for p in self.lista_productos:
            total += p.precio * p.cantidad
        print("Total inventario:", total)

    def mostrar_agotados(self):
        for p in self.lista_productos:
            if p.cantidad == 0:
                print(p.nombre)

    def guardar_archivo(self):
        archivo = open("inventario.txt", "w")
        for p in self.lista_productos:
            archivo.write(f"{p.codigo} - {p.nombre} - {p.precio} - {p.cantidad} - {p.categoria}\n")
        archivo.close()
        print("Archivo guardado")


inventario = Inventario()

while True:
    print("\n1. Registrar")
    print("2. Mostrar")
    print("3. Buscar")
    print("4. Actualizar")
    print("5. Eliminar")
    print("6. Total")
    print("7. Agotados")
    print("8. Guardar")
    print("9. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        inventario.registrar_producto()
    elif opcion == "2":
        inventario.mostrar_productos()
    elif opcion == "3":
        inventario.buscar_producto()
    elif opcion == "4":
        inventario.actualizar_producto()
    elif opcion == "5":
        inventario.eliminar_producto()
    elif opcion == "6":
        inventario.calcular_total()
    elif opcion == "7":
        inventario.mostrar_agotados()
    elif opcion == "8":
        inventario.guardar_archivo()
    elif opcion == "9":
        break