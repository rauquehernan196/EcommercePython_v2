from excepciones import ProductoNoEncontradoError, CantidadInvalidaError

class Carrito:
    def __init__(self):
        self.items = {}

    def agregar(self, producto, cantidad):
        if cantidad <= 0:
            raise CantidadInvalidaError("La cantidad debe ser mayor a 0.")
        self.items[producto] = self.items.get(producto, 0) + cantidad

    def calcular_total(self):
        return sum(prod.precio * cant for prod, cant in self.items.items())

    def mostrar(self):
        print("\n--- CARRITO DE COMPRAS ---")
        if not self.items:
            print("Tu carrito está vacío.")
            return False
        for prod, cant in self.items.items():
            print(f"{prod.id} - {prod.nombre} | Cant: {cant} | Subtotal: ${prod.precio * cant}")
        print(f"TOTAL: ${self.calcular_total()}")
        return True

    def vaciar(self):
        self.items.clear()
        
class Producto:
    def __init__(self, id_producto, nombre, categoria, precio):
        self.id = id_producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        return f"{self.id} - {self.nombre} ({self.categoria}) - ${self.precio}"


class Catalogo:
    def __init__(self, archivo_datos="catalogo.txt"):
        self.archivo_datos = archivo_datos
        self.productos = []
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        try:
            with open(self.archivo_datos, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if linea:
                        partes = linea.split(",")
                        if len(partes) == 4:
                            id_p = int(partes[0].strip())
                            nombre = partes[1].strip()
                            categoria = partes[2].strip()
                            precio = int(partes[3].strip())
                            self.productos.append(Producto(id_p, nombre, categoria, precio))
        except FileNotFoundError:
            juegos_base = [
                {"id": 1, "nombre": "Demon's Souls (PS5)", "categoria": "acción_rpg", "precio": 64990},
                {"id": 2, "nombre": "Dark Souls: Remastered", "categoria": "acción_rpg", "precio": 34990},
                {"id": 3, "nombre": "Dark Souls II: Scholar", "categoria": "acción_rpg", "precio": 29990},
                {"id": 4, "nombre": "Dark Souls III", "categoria": "acción_rpg", "precio": 45990},
                {"id": 5, "nombre": "Bloodborne", "categoria": "acción_rpg", "precio": 19990},
                {"id": 6, "nombre": "Sekiro: Shadows Die Twice", "categoria": "hack_and_slash", "precio": 49990},
                {"id": 7, "nombre": "Elden Ring", "categoria": "mundo_abierto", "precio": 52990},
                {"id": 8, "nombre": "Armored Core VI", "categoria": "mechas", "precio": 54990}
            ]
            for j in juegos_base:
                self.productos.append(Producto(j["id"], j["nombre"], j["categoria"], j["precio"]))
            self.guardar_en_archivo()

    def guardar_en_archivo(self):
        with open(self.archivo_datos, "w", encoding="utf-8") as f:
            for p in self.productos:
                f.write(f"{p.id},{p.nombre},{p.categoria},{p.precio}\n")

    def listar_todos(self):
        print("\n--- CATÁLOGO DE PRODUCTOS ---")
        print("ID | Nombre | Categoría | Precio")
        print("-" * 50)
        for p in self.productos:
            print(p)

    def buscar(self, termino):
        termino = termino.lower()
        return [p for p in self.productos if termino in p.nombre.lower() or termino in p.categoria.lower()]

    def obtener_por_id(self, id_producto):
        for p in self.productos:
            if p.id == id_producto:
                return p
        raise ProductoNoEncontradoError(f"El ID {id_producto} no existe.")

    def agregar_nuevo(self, id_producto, nombre, categoria, precio):
        try:
            self.obtener_por_id(id_producto)
            print("Error: Ya existe un producto con ese ID.")
        except ProductoNoEncontradoError:
            self.productos.append(Producto(id_producto, nombre, categoria, precio))
            self.guardar_en_archivo()
            print(f"Producto '{nombre}' añadido.")

    def actualizar(self, id_producto, nombre, categoria, precio):
        p = self.obtener_por_id(id_producto)
        p.nombre = nombre
        p.categoria = categoria
        p.precio = precio
        self.guardar_en_archivo()

    def eliminar(self, id_producto):
        p = self.obtener_por_id(id_producto)
        self.productos.remove(p)
        self.guardar_en_archivo()

