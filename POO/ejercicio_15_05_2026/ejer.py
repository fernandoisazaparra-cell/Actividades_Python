class Producto:
    def __init__(self, codigo, nombre, precio, cantidad, categoria):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.categoria = categoria


class SistemaInventario:
    def __init__(self):
        self.lista_productos = []

    def registrar_producto(self):
        codigo = input("Código: ").strip()
        nombre = input("Nombre: ").strip()
        categoria = input("Categoría: ").strip()

        if codigo == "" or nombre == "" or categoria == "":
            print("Error: no se permiten campos vacíos")
            return

        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))

        if precio < 0 or cantidad < 0:
            print("Error: valores negativos no permitidos")
            return

        for p in self.lista_productos:
            if p.codigo == codigo:
                print("Error: código repetido")
                return

        producto = Producto(codigo, nombre, precio, cantidad, categoria)
        self.lista_productos.append(producto)

        print("Producto registrado correctamente")

    def mostrar_productos(self):
        if len(self.lista_productos) == 0:
            print("No hay productos registrados")
            return

        for p in self.lista_productos:
            print(
                f"Código: {p.codigo}, "
                f"Nombre: {p.nombre}, "
                f"Precio: {p.precio}, "
                f"Cantidad: {p.cantidad}, "
                f"Categoría: {p.categoria}"
            )

    def buscar_producto(self):
        opcion = input(
            "Buscar por:\n1. Código\n2. Nombre\nSeleccione: "
        )

        if opcion == "1":
            codigo = input("Ingrese código: ")

            for p in self.lista_productos:
                if p.codigo == codigo:
                    print(
                        p.codigo,
                        p.nombre,
                        p.precio,
                        p.cantidad,
                        p.categoria
                    )
                    return

        elif opcion == "2":
            nombre = input("Ingrese nombre: ").lower()

            for p in self.lista_productos:
                if p.nombre.lower() == nombre:
                    print(
                        p.codigo,
                        p.nombre,
                        p.precio,
                        p.cantidad,
                        p.categoria
                    )
                    return

        print("Producto no encontrado")

    def actualizar_producto(self):
        codigo = input("Código del producto: ")

        for p in self.lista_productos:
            if p.codigo == codigo:

                nuevo_precio = float(input("Nuevo precio: "))
                nueva_cantidad = int(input("Nueva cantidad: "))
                nueva_categoria = input("Nueva categoría: ")

                if nuevo_precio < 0 or nueva_cantidad < 0:
                    print("Error: valores negativos no permitidos")
                    return

                if nueva_categoria == "":
                    print("Error: categoría vacía")
                    return

                p.precio = nuevo_precio
                p.cantidad = nueva_cantidad
                p.categoria = nueva_categoria

                print("Producto actualizado")
                return

        print("Producto no encontrado")

    def eliminar_producto(self):
        codigo = input("Código a eliminar: ")

        for p in self.lista_productos:
            if p.codigo == codigo:
                self.lista_productos.remove(p)
                print("Producto eliminado")
                return

        print("Producto no encontrado")

    def calcular_total_inventario(self):
        total = 0

        for p in self.lista_productos:
            total += p.precio * p.cantidad

        print("Valor total del inventario:", total)

    def mostrar_agotados(self):
        encontrados = False

        for p in self.lista_productos:
            if p.cantidad == 0:
                print(p.nombre)
                encontrados = True

        if not encontrados:
            print("No hay productos agotados")

    def guardar_archivo(self):
        with open("inventario.txt", "w") as archivo:

            for p in self.lista_productos:
                archivo.write(
                    f"{p.codigo} - "
                    f"{p.nombre} - "
                    f"{p.precio} - "
                    f"{p.cantidad} - "
                    f"{p.categoria}\n"
                )

        print("Archivo guardado correctamente")

    def menu(self):

        while True:

            print("\n===== MENÚ =====")
            print("1. Registrar producto")
            print("2. Mostrar productos")
            print("3. Buscar producto")
            print("4. Actualizar producto")
            print("5. Eliminar producto")
            print("6. Calcular total inventario")
            print("7. Mostrar agotados")
            print("8. Guardar archivo")
            print("9. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                self.registrar_producto()

            elif opcion == "2":
                self.mostrar_productos()

            elif opcion == "3":
                self.buscar_producto()

            elif opcion == "4":
                self.actualizar_producto()

            elif opcion == "5":
                self.eliminar_producto()

            elif opcion == "6":
                self.calcular_total_inventario()

            elif opcion == "7":
                self.mostrar_agotados()

            elif opcion == "8":
                self.guardar_archivo()

            elif opcion == "9":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción inválida")


sistema = SistemaInventario()
sistema.menu()