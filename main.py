from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente
from servicios.gestor_pedidos import GestorPedidos
from servicios.directorio_clientes import DirectorioClientes
from util.recursion import sumar_valores, contar_urgentes


def main() -> None:
    """Ejecutamos el menu principal de DomiRuta."""

    clientes = TablaHash[Cliente]()
    directorio = DirectorioClientes()
    gestor = GestorPedidos(clientes)

    while True:

        print("\n======= DOMIRUTA MANIZALES =======")
        print("1. Registrar cliente")
        print("2. Buscar cliente")
        print("3. Crear pedido")
        print("4. Consultar historial de pedidos")
        print("5. Mostrar clientes ordenados por codigo")
        print("6. Asignar siguiente pedido")
        print("7. Cancelar pedido")
        print("8. Ver cola de espera")
        print("9. Deshacer ultima operacion")
        print("10. Entregar pedido")
        print("11. Consultar clientes por rango de codigos")
        print("0. Salir")

        opcion = input("Seleccione una opcion: ")

        try:

            if opcion == "1":

                codigo = int(input("Codigo del cliente: "))

                if clientes.buscar(codigo) is not None:
                    print("El cliente ya existe.")
                    continue

                nombre = input("Nombre: ")
                telefono = input("Telefono: ")
                barrio = input("Barrio: ")

                cliente = Cliente(
                    codigo, nombre, telefono, barrio
                )

                if directorio.registrar_cliente(cliente):

                    clientes.insertar(codigo, cliente)

                    print("Cliente registrado correctamente.")

                else:

                    print("No se pudo registrar el cliente.")

            elif opcion == "2":

                codigo = int(input("Codigo del cliente: "))
                cliente = clientes.buscar(codigo)

                if cliente is not None:
                    print(cliente)

                else:
                    print("Cliente no encontrado.")

            elif opcion == "3":

                codigo = int(input("Codigo del cliente: "))

                if clientes.buscar(codigo) is None:
                    print("Cliente no encontrado.")
                    continue

                descripcion = input("Descripcion del pedido: ")
                valor = float(input("Valor del pedido: "))

                if valor <= 0:
                    print("El valor debe ser mayor que cero.")
                    continue

                barrio = input("Barrio de destino: ")
                respuesta = input("Es urgente? (s/n): ").lower()

                if respuesta != "s" and respuesta != "n":
                    print("Respuesta no valida.")
                    continue

                urgente = respuesta == "s"

                pedido = gestor.crear_pedido(
                    codigo,
                    descripcion,
                    valor,
                    barrio,
                    urgente
                )

                if pedido is not None:

                    print("Pedido creado correctamente.")
                    print("ID del pedido:", pedido.id)

                else:

                    print("No se pudo crear el pedido.")

            elif opcion == "4":

                codigo = int(input("Codigo del cliente: "))
                cliente = clientes.buscar(codigo)

                if cliente is None:
                    print("Cliente no encontrado.")
                    continue

                if cliente.historial.esta_vacia():
                    print("El cliente no tiene pedidos.")
                    continue

                print("\nHistorial de pedidos:")

                actual = cliente.historial._cabeza

                while actual is not None:

                    print(actual._dato)
                    actual = actual._siguiente

                total = sumar_valores(cliente.historial._cabeza)
                urgentes = contar_urgentes(cliente.historial._cabeza)

                print("Cantidad:", len(cliente.historial))
                print("Valor total: $", total)
                print("Pedidos urgentes:", urgentes)

            elif opcion == "5":

                resultado = directorio.reporte_ordenado()

                if resultado.esta_vacia():

                    print("No hay clientes registrados.")

                else:

                    print("\n--- CLIENTES ORDENADOS ---")

                    actual = resultado._cabeza

                    while actual is not None:

                        print(actual._dato)
                        actual = actual._siguiente

            elif opcion == "6":

                pedido = gestor.asignar_siguiente()

                if pedido is None:

                    print("No hay pedidos en espera.")

                else:

                    print("Pedido asignado correctamente:")
                    print(pedido)

            elif opcion == "7":

                id_pedido = int(input("ID del pedido: "))

                if gestor.cancelar_pedido(id_pedido):

                    print("Pedido cancelado correctamente.")

                else:

                    print("No se pudo cancelar el pedido.")

            elif opcion == "8":

                gestor.mostrar_cola()

            elif opcion == "9":

                operacion = gestor.deshacer()

                if operacion is None:

                    print("No hay operaciones para deshacer.")

                else:

                    print("Operacion deshecha:")
                    print(operacion)

            elif opcion == "10":

                id_pedido = int(input("ID del pedido: "))

                if gestor.entregar_pedido(id_pedido):

                    print("Pedido entregado correctamente.")

                else:

                    print("No se pudo entregar el pedido.")

            elif opcion == "11":

                minimo = int(input("Codigo minimo: "))
                maximo = int(input("Codigo maximo: "))

                if minimo > maximo:

                    print("El rango no es valido.")
                    continue

                resultado = directorio.reporte_rango(
                    minimo, maximo
                )

                if resultado.esta_vacia():

                    print("No hay clientes en este rango.")

                else:

                    print("\n--- CLIENTES POR RANGO ---")

                    actual = resultado._cabeza

                    while actual is not None:

                        print(actual._dato)
                        actual = actual._siguiente

                    print("Clientes encontrados:", len(resultado))

            elif opcion == "0":

                print("Gracias por utilizar DomiRuta.")
                break

            else:

                print("Opcion no valida.")

        except ValueError:

            print("Error: Ingrese un valor numerico valido.")


if __name__ == "__main__":
    main()        