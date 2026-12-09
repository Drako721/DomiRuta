from estructuras.lista_enlazada import ListaEnlazada
from modelo.pedido import Pedido
from modelo.cliente import Cliente
from util.recursion import (sumar_valores,contar_urgentes,buscar_recursivo,invertir_lista)
#-----------------------------------------------------------------------------------------------#
lista = ListaEnlazada()
assert lista.eliminar(10) is False
print("Eliminar de lista vacía:", lista.eliminar(10))

lista.insertar_inicio(10)
lista.insertar_final(30)
lista.insertar_en(1, 20)

print("Lista:", lista)
print("Buscar 20:", lista.buscar(20))
print("Buscar 50:", lista.buscar(50))
print("Obtener posición 2:", lista.obtener(2))
print("Cantidad:", len(lista))

lista.eliminar(20)
print("Lista después de eliminar:", lista)

try:
    lista.obtener(10)
except IndexError:
    print("Posición inválida detectada")

#-----------------------------------------------------------------------------------------------#

print("\n--- PRUEBA DE CLIENTES Y PEDIDOS ---")

cliente = Cliente(1, "Juan Perez", "3101234567", "Centro")

pedido1 = Pedido(101, 1, "Hamburguesa", 25000, "Centro", False)
pedido2 = Pedido(102, 1, "Pizza", 35000, "Centro", True)

cliente.historial.insertar_final(pedido1)
cliente.historial.insertar_final(pedido2)

print("Cliente:")
print(cliente)

print("\nHistorial de pedidos:")
print(cliente.historial)

print("\nCantidad de pedidos:", len(cliente.historial))

#-----------------------------------------------------------------------------------------------#

print("\n--- PRUEBAS DE RECURSION ---")

print("Valor total:", sumar_valores(cliente.historial._cabeza))

print("Pedidos urgentes:",
      contar_urgentes(cliente.historial._cabeza))

# Creamos una lista para probar la búsqueda y la inversión.
lista_recursiva = ListaEnlazada()

lista_recursiva.insertar_final(1)
lista_recursiva.insertar_final(2)
lista_recursiva.insertar_final(3)
lista_recursiva.insertar_final(4)

print("Buscar 3:",
      buscar_recursivo(lista_recursiva._cabeza, 3))

print("Buscar 8:",
      buscar_recursivo(lista_recursiva._cabeza, 8))

print("Lista original:", lista_recursiva)

# Guardamos la cabeza anterior, que será la nueva cola.
cabeza_anterior = lista_recursiva._cabeza

lista_recursiva._cabeza = invertir_lista(lista_recursiva._cabeza)
lista_recursiva._cola = cabeza_anterior

print("Lista invertida:", lista_recursiva)

assert str(lista_recursiva) == "4 -> 3 -> 2 -> 1"

print("Prueba de inversion: exitosa")

#------------------------------------------------------------------------------------------------#

from estructuras.pila import Pila

print("\n--- PRUEBAS DE PILA ---")

pila = Pila()

pila.apilar(10)
pila.apilar(20)
pila.apilar(30)

print("Cima:", pila.cima())
print("Cantidad:", len(pila))

print("Desapilamos:", pila.desapilar())
print("Desapilamos:", pila.desapilar())
print("Desapilamos:", pila.desapilar())

print("Pila vacía:", pila.esta_vacia())

try:
    pila.desapilar()
except IndexError:
    print("Error de pila vacía detectado correctamente")

#------------------------------------------------------------------------------------------------#
from modelo.operacion import Operacion
from modelo.pedido import Pedido, EstadoPedido
from estructuras.pila import Pila

#------------------------------------------------------------------------------------------------#

print("\n--- PRUEBA DE DESHACER OPERACION ---")

pedido_prueba = Pedido(101, 1, "Pizza", 35000, "Centro", True)

pila_operaciones = Pila[Operacion]()

print("Estado inicial:", pedido_prueba.estado.value)

# Guardamos la operacion antes de cancelar.
operacion = Operacion("Cancelar",pedido_prueba,pedido_prueba.estado)

pila_operaciones.apilar(operacion)

# Cancelamos el pedido.
pedido_prueba.estado = EstadoPedido.CANCELADO

print("Estado actual:", pedido_prueba.estado.value)

# Deshacemos la ultima operacion.
ultima = pila_operaciones.desapilar()

ultima.dato_afectado.estado = ultima.estado_anterior

print("Estado despues de deshacer:", pedido_prueba.estado.value)

assert pedido_prueba.estado == EstadoPedido.EN_ESPERA

print("Prueba exitosa")

#------------------------------------------------------------------------------------------------#


from estructuras.cola import Cola

print("\n--- PRUEBAS DE COLA ---")

cola = Cola()

cola.encolar(10)
cola.encolar(20)
cola.encolar(30)

print("Frente:", cola.frente())
print("Cantidad:", len(cola))

print("Desencolamos:", cola.desencolar())
print("Desencolamos:", cola.desencolar())
print("Desencolamos:", cola.desencolar())

print("Cola vacia:", cola.esta_vacia())

try:
    cola.desencolar()
except IndexError:
    print("Error de cola vacia detectado correctamente")

#-----------------------------------------------------------------------------------------------#


from estructuras.cola_prioridad import ColaPrioridad

print("\n--- PRUEBAS DE COLA DE PRIORIDAD ---")

cola_prioridad = ColaPrioridad()

cola_prioridad.encolar("A", False)
cola_prioridad.encolar("B", True)
cola_prioridad.encolar("C", False)
cola_prioridad.encolar("D", True)

print("Cantidad:", len(cola_prioridad))
print("Frente:", cola_prioridad.frente())

primero = cola_prioridad.desencolar()
segundo = cola_prioridad.desencolar()
tercero = cola_prioridad.desencolar()
cuarto = cola_prioridad.desencolar()

print("Orden de salida:", primero, segundo, tercero, cuarto)

assert primero == "B"
assert segundo == "D"
assert tercero == "A"
assert cuarto == "C"

print("Cola vacia:", cola_prioridad.esta_vacia())
print("Prueba exitosa")

#-----------------------------------------------------------------------------------------------#

from estructuras.tabla_hash import TablaHash

print("\n--- PRUEBAS DE TABLA HASH ---")

tabla = TablaHash()

# Prueba de insercion y colisiones
tabla.insertar(3, "Juan")
tabla.insertar(14, "Maria")
tabla.insertar(25, "Carlos")

print("Buscar codigo 3:", tabla.buscar(3))
print("Buscar codigo 14:", tabla.buscar(14))
print("Buscar codigo 25:", tabla.buscar(25))

assert tabla.buscar(3) == "Juan"
assert tabla.buscar(14) == "Maria"
assert tabla.buscar(25) == "Carlos"

print("Prueba de colisiones exitosa")

# Prueba de busqueda de una clave inexistente
assert tabla.buscar(99) is None

print("Prueba de busqueda exitosa")

# Prueba de actualizacion
print("\n--- PRUEBA DE ACTUALIZACION ---")

tabla.insertar(3, "Juan David")

assert tabla.buscar(3) == "Juan David"
assert len(tabla) == 3

print("Dato actualizado:", tabla.buscar(3))
print("Prueba de actualizacion exitosa")

# Prueba de eliminacion
print("\n--- PRUEBA DE ELIMINACION ---")

print("Cantidad antes de eliminar:", len(tabla))

assert tabla.eliminar(14) == True
assert tabla.buscar(14) is None
assert len(tabla) == 2

print("Buscar codigo eliminado:", tabla.buscar(14))

# Verificamos que los demas datos siguen almacenados
assert tabla.buscar(3) == "Juan David"
assert tabla.buscar(25) == "Carlos"

# Intentamos eliminar una clave inexistente
assert tabla.eliminar(99) == False

print("Cantidad despues de eliminar:", len(tabla))
print("Prueba de eliminacion exitosa")

# Prueba de redimensionamiento
print("\n--- PRUEBA DE REDIMENSIONAMIENTO ---")

tabla2 = TablaHash()

print("Capacidad inicial:", tabla2._capacidad)

for i in range(1, 13):
    tabla2.insertar(i, i)

print("Capacidad actual:", tabla2._capacidad)
print("Cantidad de elementos:", len(tabla2))
print("Factor de carga:", tabla2.factor_carga())

# Verificamos que no se perdieron elementos
for i in range(1, 13):
    assert tabla2.buscar(i) == i

assert tabla2._capacidad == 23
assert len(tabla2) == 12
assert tabla2.factor_carga() <= 0.75

print("Prueba de redimensionamiento exitosa")

print("\nTODAS LAS PRUEBAS DE TABLA HASH EXITOSAS")

#-----------------------------------------------------------------------------------------------#

from servicios.gestor_pedidos import GestorPedidos
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente
from modelo.pedido import EstadoPedido

print("\n--- PRUEBAS DEL GESTOR DE PEDIDOS ---")

clientes_hash = TablaHash()

cliente_prueba = Cliente(
    123, "Juan", "3101234567", "Centro"
)

clientes_hash.insertar(123, cliente_prueba)

gestor = GestorPedidos(clientes_hash)

# Prueba de creacion de pedidos

pedido_normal = gestor.crear_pedido(
    123, "Hamburguesa", 25000, "Centro", False
)

pedido_urgente = gestor.crear_pedido(
    123, "Pizza", 35000, "Centro", True
)

assert pedido_normal is not None
assert pedido_urgente is not None
assert len(cliente_prueba.historial) == 2

print("Prueba de creacion exitosa")


# Prueba de busqueda

assert gestor.buscar_pedido(pedido_normal.id) == pedido_normal
assert gestor.buscar_pedido(999) is None

print("Prueba de busqueda exitosa")


# Prueba de asignacion

asignado = gestor.asignar_siguiente()

assert asignado == pedido_urgente
assert asignado.estado == EstadoPedido.ASIGNADO

print("Pedido asignado:", asignado.descripcion)
print("Prueba de asignacion exitosa")


# Prueba de entrega

assert gestor.entregar_pedido(pedido_urgente.id)
assert pedido_urgente.estado == EstadoPedido.ENTREGADO

print("Prueba de entrega exitosa")


# Prueba de deshacer entrega

operacion_deshecha = gestor.deshacer()

assert isinstance(operacion_deshecha, Operacion)
assert operacion_deshecha.tipo == "entregar"

assert pedido_urgente.estado == EstadoPedido.ASIGNADO

print("Prueba de deshacer entrega exitosa")
# Prueba de cancelacion

assert gestor.cancelar_pedido(pedido_normal.id)
assert pedido_normal.estado == EstadoPedido.CANCELADO

print("Estado del pedido:", pedido_normal.estado.value)
print("Prueba de cancelacion exitosa")


# Prueba de deshacer cancelacion

gestor.deshacer()

assert pedido_normal.estado == EstadoPedido.EN_ESPERA

print("Estado restaurado:", pedido_normal.estado.value)
print("Prueba de deshacer cancelacion exitosa")


# Prueba de deshacer asignacion

gestor.deshacer()

assert pedido_urgente.estado == EstadoPedido.EN_ESPERA

print("Prueba de deshacer asignacion exitosa")


# Prueba de prioridad restaurada

assert gestor.asignar_siguiente() == pedido_urgente

print("Prueba de prioridad restaurada exitosa")


# Prueba de deshacer creacion

gestor.deshacer()
gestor.deshacer()

assert gestor.buscar_pedido(pedido_urgente.id) is None
assert len(cliente_prueba.historial) == 1

print("Prueba de deshacer creacion exitosa")


# Prueba de consistencia de la cola

assert gestor.asignar_siguiente() == pedido_normal
assert gestor.asignar_siguiente() is None

print("Prueba de consistencia de la cola exitosa")


# Prueba de cliente inexistente

assert gestor.crear_pedido(
    999, "Pizza", 35000, "Centro", False
) is None

print("Prueba de cliente inexistente exitosa")


# Prueba de restauracion del orden FIFO

gestor_fifo = GestorPedidos(clientes_hash)

pedido_a = gestor_fifo.crear_pedido(
    123, "A", 10000, "Centro", False
)

pedido_b = gestor_fifo.crear_pedido(
    123, "B", 10000, "Centro", False
)

pedido_c = gestor_fifo.crear_pedido(
    123, "C", 10000, "Centro", False
)

assert gestor_fifo.cancelar_pedido(pedido_b.id)

gestor_fifo.deshacer()

assert gestor_fifo.asignar_siguiente() == pedido_a
assert gestor_fifo.asignar_siguiente() == pedido_b
assert gestor_fifo.asignar_siguiente() == pedido_c

print("Prueba de restauracion FIFO exitosa")


# Prueba de deshacer con pila vacia

gestor_vacio = GestorPedidos(TablaHash())

assert gestor_vacio.deshacer() is None

print("Prueba de pila vacia exitosa")

print("\nTODAS LAS PRUEBAS DEL GESTOR EXITOSAS")

#-----------------------------------------------------------------------------------------------#

from estructuras.arbol_bst import ArbolBST


def probar_arbol_bst() -> None:
    """Comprobamos el funcionamiento del arbol BST."""

    print("\n--- PRUEBAS DEL ARBOL BST ---")

    arbol = ArbolBST[int]()

    # Prueba de arbol vacio

    assert arbol.esta_vacio()
    assert arbol.buscar(50) is None
    assert arbol.eliminar(50) is False
    assert arbol.contar_nodos() == 0
    assert arbol.contar_hojas() == 0
    assert arbol.altura() == -1
    assert arbol.minimo() is None
    assert arbol.maximo() is None

    print("Prueba de arbol vacio exitosa")

    # Prueba de insercion

    assert arbol.insertar(50)
    assert arbol.insertar(30)
    assert arbol.insertar(70)
    assert arbol.insertar(20)
    assert arbol.insertar(40)
    assert arbol.insertar(60)
    assert arbol.insertar(80)

    assert arbol.contar_nodos() == 7

    print("Prueba de insercion exitosa")

    # Prueba de duplicados

    assert arbol.insertar(50) is False
    assert arbol.contar_nodos() == 7

    print("Prueba de duplicados exitosa")

    # Prueba de busqueda

    assert arbol.buscar(40) == 40
    assert arbol.buscar(80) == 80
    assert arbol.buscar(100) is None

    print("Prueba de busqueda exitosa")

    # Prueba de minimo y maximo

    assert arbol.minimo() == 20
    assert arbol.maximo() == 80

    print("Prueba de minimo y maximo exitosa")

    # Prueba de altura y hojas

    assert arbol.altura() == 2
    assert arbol.contar_hojas() == 4

    print("Prueba de altura y hojas exitosa")

    # Prueba de recorrido inorden

    assert str(arbol.inorden()) == (
        "20 -> 30 -> 40 -> 50 -> 60 -> 70 -> 80"
    )

    print("Inorden:", arbol.inorden())
    print("Prueba de inorden exitosa")

    # Prueba de recorrido preorden

    assert str(arbol.preorden()) == (
        "50 -> 30 -> 20 -> 40 -> 70 -> 60 -> 80"
    )

    print("Preorden:", arbol.preorden())
    print("Prueba de preorden exitosa")

    # Prueba de recorrido postorden

    assert str(arbol.postorden()) == (
        "20 -> 40 -> 30 -> 60 -> 80 -> 70 -> 50"
    )

    print("Postorden:", arbol.postorden())
    print("Prueba de postorden exitosa")

    # Prueba de recorrido por niveles

    assert str(arbol.por_niveles()) == (
        "50 -> 30 -> 70 -> 20 -> 40 -> 60 -> 80"
    )

    print("Por niveles:", arbol.por_niveles())
    print("Prueba por niveles exitosa")

    # Eliminar raiz con dos hijos

    assert arbol.eliminar(50)
    assert arbol.buscar(50) is None
    assert arbol.contar_nodos() == 6

    assert str(arbol.inorden()) == (
        "20 -> 30 -> 40 -> 60 -> 70 -> 80"
    )

    print("Inorden despues de eliminar:", arbol.inorden())
    print("Prueba de eliminar dos hijos exitosa")

    # Eliminar nodo sin hijos

    assert arbol.eliminar(20)
    assert arbol.buscar(20) is None
    assert arbol.contar_nodos() == 5

    print("Prueba de eliminar hoja exitosa")

    # Eliminar nodo con un hijo

    assert arbol.eliminar(30)
    assert arbol.buscar(30) is None
    assert arbol.contar_nodos() == 4

    assert str(arbol.inorden()) == (
        "40 -> 60 -> 70 -> 80"
    )

    print("Prueba de eliminar un hijo exitosa")

    # Eliminar un elemento inexistente

    assert arbol.eliminar(999) is False

    print("Prueba de eliminacion inexistente exitosa")

    print("\nTODAS LAS PRUEBAS DEL BST EXITOSAS")


probar_arbol_bst()

#--------------------------------------------------------------------------------------------------------------#

from servicios.directorio_clientes import DirectorioClientes
from modelo.cliente import Cliente


def probar_directorio_clientes() -> None:
    """Comprobamos el directorio de clientes."""

    print("\n--- PRUEBAS DEL DIRECTORIO ---")

    directorio = DirectorioClientes()

    # Prueba de directorio vacio

    assert directorio.esta_vacio()
    assert directorio.cantidad_clientes() == 0

    print("Prueba de directorio vacio exitosa")

    # Creamos los clientes

    cliente1 = Cliente(50, "Juan", "3101111111", "Centro")
    cliente2 = Cliente(30, "Maria", "3102222222", "Chipre")
    cliente3 = Cliente(70, "Carlos", "3103333333", "Palermo")
    cliente4 = Cliente(20, "Ana", "3104444444", "Centro")
    cliente5 = Cliente(40, "Pedro", "3105555555", "Milan")

    # Prueba de registro

    assert directorio.registrar_cliente(cliente1)
    assert directorio.registrar_cliente(cliente2)
    assert directorio.registrar_cliente(cliente3)
    assert directorio.registrar_cliente(cliente4)
    assert directorio.registrar_cliente(cliente5)

    assert directorio.cantidad_clientes() == 5

    print("Prueba de registro exitosa")

    # Prueba de duplicados

    duplicado = Cliente(50, "Luis", "3106666666", "Centro")

    assert directorio.registrar_cliente(duplicado) is False
    assert directorio.cantidad_clientes() == 5

    print("Prueba de duplicados exitosa")

    # Prueba de reporte ordenado

    resultado = directorio.reporte_ordenado()

    assert len(resultado) == 5

    assert resultado.obtener(0).codigo == 20
    assert resultado.obtener(1).codigo == 30
    assert resultado.obtener(2).codigo == 40
    assert resultado.obtener(3).codigo == 50
    assert resultado.obtener(4).codigo == 70

    print("Prueba de reporte ordenado exitosa")

    # Prueba de reporte por rango

    resultado = directorio.reporte_rango(30, 50)

    assert len(resultado) == 3

    assert resultado.obtener(0).codigo == 30
    assert resultado.obtener(1).codigo == 40
    assert resultado.obtener(2).codigo == 50

    print("Prueba de reporte por rango exitosa")

    # Prueba de rango sin resultados

    resultado = directorio.reporte_rango(100, 200)

    assert len(resultado) == 0

    print("Prueba de rango vacio exitosa")

    # Prueba de rango incorrecto

    resultado = directorio.reporte_rango(80, 20)

    assert len(resultado) == 0

    print("Prueba de rango incorrecto exitosa")

    # Prueba de limites iguales

    resultado = directorio.reporte_rango(40, 40)

    assert len(resultado) == 1
    assert resultado.obtener(0).codigo == 40

    print("Prueba de limites iguales exitosa")

    print("\nTODAS LAS PRUEBAS DEL DIRECTORIO EXITOSAS")


probar_directorio_clientes()
