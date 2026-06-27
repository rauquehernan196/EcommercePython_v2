from modelos import Carrito

class Usuario:
    def __init__(self, username):
        self.username = username

    def mostrar_menu(self):
        pass

class Admin(Usuario):
    def mostrar_menu(self):
        print(f"\n=== Menú de ADMINISTRADOR ({self.username}) ===")
        print("1) Listar productos del catálogo")
        print("2) Crear producto nuevo")
        print("3) Actualizar un producto")
        print("4) Eliminar un producto")
        print("0) Cerrar sesión / Volver")

class Cliente(Usuario):
    def __init__(self, username="Cliente"):
        super().__init__(username)
        self.carrito = Carrito()

    def mostrar_menu(self):
        print(f"\n=== Menú de CLIENTE ({self.username}) ===")
        print("1) Ver catálogo de productos")
        print("2) Buscar producto por nombre/categoría")
        print("3) Agregar producto al carrito")
        print("4) Ver carrito")
        print("5) Confirmar compra")
        print("0) Cerrar sesión / Volver")