# ==========================
# CLASE USUARIO
# ==========================

class Usuario:

    def __init__(self, documento, nombre, correo, rol, estado):
        self.documento = documento
        self.nombre = nombre
        self.correo = correo
        self.rol = rol
        self.estado = estado

 # ==========================
 # CLASE SISTEMA USUARIOS
 # ==========================       

class SistemaUsuarios:

    def __init__(self):
        self.lista_usuarios = []

        
    def registrar_usuario(self):

        documento = input("Documento: ")
        nombre = input("Nombre: ")
        correo = input("Correo: ")

        rol = input("Rol (Administrador/Aprendiz/Instructor): ")
        estado = input("Estado (Activo/Inactivo): ")

       
        rol = rol.strip().capitalize()
        estado = estado.strip().capitalize()

        roles_validos = ["Administrador", "Aprendiz", "Instructor"]
        estados_validos = ["Activo", "Inactivo"]

        if documento == "" or nombre == "" or correo == "":
            print("Error: campos vacíos")
            return

        if "@" not in correo:
            print("Error: correo inválido")
            return

        if rol not in roles_validos:
            print("Error: rol no válido")
            return

        if estado not in estados_validos:
            print("Error: estado no válido")
            return

        # DOCUMENTO ÚNICO
        for u in self.lista_usuarios:
            if u.documento == documento:
                print("Error: documento ya existe")
                return

        usuario = Usuario(documento, nombre, correo, rol, estado)
        self.lista_usuarios.append(usuario)

        print("Usuario registrado correctamente")
    
    
    # Mostrar usuarios

    def mostrar_usuarios(self):

        if len(self.lista_usuarios) == 0:
            print("No hay usuarios registrados")
            return

        for u in self.lista_usuarios:
            print("\n-------------------")
            print("Documento:", u.documento)
            print("Nombre:", u.nombre)
            print("Correo:", u.correo)
            print("Rol:", u.rol)
            print("Estado:", u.estado)

    # Buscar usuario

    def buscar_usuario(self):

        opcion = input("Buscar por 1.Documento o 2.Correo: ")

        if opcion == "1":
            documento = input("Documento: ")

            for u in self.lista_usuarios:
                if u.documento == documento:
                    print("Encontrado:")
                    print(u.documento, u.nombre, u.correo, u.rol, u.estado)
                    return

        elif opcion == "2":
            correo = input("Correo: ")

            for u in self.lista_usuarios:
                if u.correo == correo:
                    print("Encontrado:")
                    print(u.documento, u.nombre, u.correo, u.rol, u.estado)
                    return

        print("Usuario no encontrado")

    
    # Actualizar usuario

    def actualizar_usuario(self):

        documento = input("Documento del usuario: ")

        for u in self.lista_usuarios:
            if u.documento == documento:

                u.nombre = input("Nuevo nombre: ")
                nuevo_correo = input("Nuevo correo: ")
                nuevo_rol = input("Nuevo rol: ")
                u.estado = input("Nuevo estado: ")

                if "@" in nuevo_correo:
                    u.correo = nuevo_correo

                roles_validos = ["Administrador", "Aprendiz", "Instructor"]
                if nuevo_rol in roles_validos:
                    u.rol = nuevo_rol

                print("Usuario actualizado")
                return

        print("Usuario no encontrado")

     # Eliminar usuario

    def eliminar_usuario(self):

        documento = input("Documento a eliminar: ")

        for u in self.lista_usuarios:
            if u.documento == documento:
                self.lista_usuarios.remove(u)
                print("Usuario eliminado")
                return

        print("Usuario no encontrado")

   # Mostrar usuarios activos

    def mostrar_activos(self):

        print("Usuarios activos:")

        for u in self.lista_usuarios:
            if u.estado == "Activo":
                print(u.nombre, "-", u.rol)

    
    def contar_roles(self):

        admin = 0
        aprendiz = 0
        instructor = 0

        for u in self.lista_usuarios:

            if u.rol == "Administrador":
                admin += 1
            elif u.rol == "Aprendiz":
                aprendiz += 1
            elif u.rol == "Instructor":
                instructor += 1

        print("Administradores:", admin)
        print("Aprendices:", aprendiz)
        print("Instructores:", instructor)
    
    
    def guardar_archivo(self):

        archivo = open("usuarios.txt", "w")

        for u in self.lista_usuarios:
            archivo.write(f"{u.documento} - {u.nombre} - {u.correo} - {u.rol} - {u.estado}\n")

        archivo.close()
        print("Archivo guardado")

    def menu(self):
        while True:

            print("\n1. Registrar")
            print("2. Mostrar")
            print("3. Buscar")
            print("4. Actualizar")
            print("5. Eliminar")
            print("6. Activos")
            print("7. Contar roles")
            print("8. Guardar archivo")
            print("9. Salir")

            opcion = input("Seleccione: ")

            if opcion == "1":
                self.registrar_usuario()

            elif opcion == "2":
                 self.mostrar_usuarios()

            elif opcion == "3":
                self.buscar_usuario()

            elif opcion == "4":
                self.actualizar_usuario()

            elif opcion == "5":
                self.eliminar_usuario()

            elif opcion == "6":
                self.mostrar_activos()

            elif opcion == "7":
                self.contar_roles()

            elif opcion == "8":
               self.guardar_archivo()

            elif opcion == "9":
                print("Saliendo...")
                break

            else:
                print("Opción inválida")

sistema = SistemaUsuarios()
sistema.menu()
