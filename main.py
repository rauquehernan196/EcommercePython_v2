from datetime import datetime
from modelos import Catalogo
from usuarios import Admin, Cliente
from excepciones import ProductoNoEncontradoError, CantidadInvalidaError

class TiendaApp:
    def __init__(self):
        self.catalogo = Catalogo()

    def menu(self):
        while True:
            print("\n=== SISTEMA ECOMMERCE POO ===")
            print("1) Ingresar como ADMINISTRADOR")
            print("2) Ingresar como CLIENTE")
            print("0) Salir")
            rol_opcion = input("Seleccione un rol: ").strip()

            if rol_opcion == "1":
                self.bucle_admin(Admin("Admin_Saga"))
            elif rol_opcion == "2":
                self.bucle_cliente(Cliente("Jugador_Soulslike"))
            elif rol_opcion == "0":
                print("\n¡Hasta luego!")
                break
            else:
                print("\nOpción inválida.")

    def bucle_admin(self, admin_user):
        while True:
            admin_user.mostrar_menu()
            opc = input("Seleccione opción: ").strip()
            try:
                if opc == "1":
                    self.catalogo.listar_todos()
                elif opc == "2":
                    id_p = int(input("ID: "))
                    nom = input("Nombre: ").strip()
                    cat = input("Categoría: ").strip()
                    pre = int(input("Precio: "))
                    self.catalogo.agregar_nuevo(id_p, nom, cat, pre)
                elif opc == "3":
                    id_p = int(input("ID del producto a modificar: "))
                    nom = input("Nuevo Nombre: ").strip()
                    cat = input("Nueva Categoría: ").strip()
                    pre = int(input("Nuevo Precio: "))
                    self.catalogo.actualizar(id_p, nom, cat, pre)
                    print("Modificado con éxito.")
                elif opc == "4":
                    id_p = int(input("ID del producto a eliminar: "))
                    self.catalogo.eliminar(id_p)
                    print("Eliminado con éxito.")
                elif opc == "0":
                    break
            except ValueError:
                print("\nError: Ingrese valores numéricos correctos.")
            except ProductoNoEncontradoError as e:
                print(f"\nError: {e}")

    def bucle_cliente(self, cliente_user):
        while True:
            cliente_user.mostrar_menu()
            opc = input("Seleccione opción: ").strip()
            try:
                if opc == "1":
                    self.catalogo.listar_todos()
                elif opc == "2":
                    term = input("\nTérmino de búsqueda: ").strip()
                    res = self.catalogo.buscar(term)
                    for p in res: print(p)
                elif opc == "3":
                    id_p = int(input("ID del producto: "))
                    prod = self.catalogo.obtener_por_id(id_p)
                    cant = int(input(f"¿Cuántas unidades de '{prod.nombre}'?: "))
                    cliente_user.carrito.agregar(prod, cant)
                    print("Agregado al carrito.")
                elif opc == "4":
                    cliente_user.carrito.mostrar()
                elif opc == "5":
                    if not cliente_user.carrito.items:
                        print("\nEl carrito está vacío.")
                        continue
                    with open("ordenes.txt", "a", encoding="utf-8") as f:
                        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        f.write(f"--- ORDEN: {fecha} ---\n")
                        for prod, cant in cliente_user.carrito.items.items():
                            f.write(f"{prod.nombre} x {cant} - Subtotal: ${prod.precio * cant}\n")
                        f.write(f"TOTAL: ${cliente_user.carrito.calcular_total()}\n\n")
                    cliente_user.carrito.vaciar()
                    print("\n¡Compra registrada en ordenes.txt!")
                elif opc == "0":
                    break
            except ValueError:
                print("\nError: Entrada inválida.")
            except (ProductoNoEncontradoError, CantidadInvalidaError) as e:
                print(f"\nError: {e}")

if __name__ == "__main__":
    app = TiendaApp()
    app.menu()