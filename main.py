from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente 
from modelo.pedido import Pedido
from util.recursion import sumar_valores, contar_urgentes

def buscar_cliente(clientes : ListaEnlazada[Cliente],codigo : int) -> Cliente | None:
    """Buscamos a un cliente por su codigo"""
    actual = clientes._cabeza
    while actual is not None:
        if actual._dato.codigo == codigo:
            return actual._dato

        actual= actual._siguiente

    return None

def main() -> None:
    """Ejecutamos el menu principal de DomiRuta"""

    clientes = ListaEnlazada[Cliente]()
    id_pedido = 1

    while True :
        print("\n======= DOMIRUTA MANIZALES =======")
        print("1. Registrar cliente")
        print("2. Buscar cliente")
        print("3. Crear pedido")
        print("4. Consultar historial de pedidos")
        print("5. Mostrar clientes registrados")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                codigo = int(input("codigo del cliente: "))

                if buscar_cliente(clientes, codigo) is not None:
                    print("El cliente ya existe.")
                    continue 

                nombre = input("Nombre: ")
                telefono= input("Telefono: ")
                barrio = input("Barrio: ")

                cliente = Cliente(codigo,nombre,telefono,barrio)
                clientes.insertar_final(cliente)

                print("Cliente registrado correctamente.")

            elif opcion == "2":
                codigo = int(input("Codigo del cliente :"))
                cliente = buscar_cliente(clientes,codigo)

                if cliente is not None :
                    print(cliente)
                else:
                    print("Cliente no encontrado.")

            elif opcion == "3":
                codigo=int(input("codigo del cliente: "))
                cliente = buscar_cliente(clientes,codigo)

                if cliente is None:
                    print("Cliente no encontrado.")
                    continue 

                descripcion = input("Descripcion del pedido: ")
                valor = float(input("Valor del pedido: "))

                if valor <= 0:
                    print("El valor debe ser mayor que cero.")
                    continue 

                barrio_destino = input("Barrio de destino: ")
                respuesta = input("¿Es urgente? (s/n):").lower()

                if respuesta != "s" and respuesta != "n":
                    print("Respuesta no valida.")
                    continue

                urgente = respuesta == "s"
                pedido = Pedido(id_pedido,codigo,descripcion,valor,barrio_destino,urgente)
                cliente.historial.insertar_final(pedido)

                print("Pedido creado correctamente.")
                print("ID del pedido: ", id_pedido)
                id_pedido += 1

            elif opcion == "4":
                codigo = int(input("Codigo del cliente: "))
                cliente = buscar_cliente(clientes, codigo)

                if cliente is None:
                    print("Cliente no encontrado.")
                    continue 

                if cliente.historial.esta_vacia():
                    print("El cliente no tiene pedido.")
                    continue

                print ("\nHistorial de pedidos: ")
                actual = cliente.historial._cabeza

                while actual is not None :
                    print(actual._dato)
                    actual = actual._siguiente

                total= sumar_valores(cliente.historial._cabeza)
                urgentes = contar_urgentes(cliente.historial._cabeza)

                print ("\nCantidad de pedidos: ", len(cliente.historial))
                print ("Valor total: $", total)
                print ("Pedidos urgentes: ", urgentes)
                
            elif opcion == "5":

                if clientes.esta_vacia():
                    print("No hay clientes registrados.")
                else:
                    actual = clientes._cabeza

                    while actual is not None:
                        print(actual._dato)
                        actual = actual._siguiente

            elif opcion == "6":
                print ("Gracias por utilizar DomiRuta")
                break 

            else:
                print("Opcion no valida")

        except ValueError:
            print("Error: Ingrese un valor numerico valido.")

if __name__ == "__main__":
    main()