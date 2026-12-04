from typing import Optional 

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash

from modelo.cliente import Cliente
from modelo.pedido import EstadoPedido
from modelo.operacion import Operacion

from modelo.cliente import Cliente
from modelo.pedido import Pedido, EstadoPedido

class GestorPedidos:
    """gestionamos los pedidos de DomiRuta"""

    def __init__(self, clientes: TablaHash[Cliente]) -> None:
        """inicializamos las estructuras necesarias."""
        self._clientes = clientes
        self._pedidos = ListaEnlazada[Pedido]()
        self._cola = ColaPrioridad[Pedido]()
        self._operaciones = Pila[Operacion]()
        self._id_pedido = 1

    def crear_pedido(self, codigo_cliente: int,
                     descripcion: str, valor: float,
                     barrio: str, urgente: bool) -> Optional[Pedido]:
        """Creamos y registramos un pedido."""

        cliente = self._clientes.buscar(codigo_cliente)

        if cliente is None:
            return None

        pedido = Pedido(
            self._id_pedido,
            codigo_cliente,
            descripcion,
            valor,
            barrio,
            urgente
        )

        self._pedidos.insertar_final(pedido)
        cliente.historial.insertar_final(pedido)
        self._cola.encolar(pedido, urgente)

        operacion = Operacion("crear", pedido)
        self._operaciones.apilar(operacion)

        self._id_pedido += 1

        return pedido

    def buscar_pedido(self, id_pedido: int) -> Optional[Pedido]:
        """buscamos un pedido por su identificador."""

        actual = self._pedidos._cabeza

        while actual is not None:
            if actual._dato.id == id_pedido:
               return actual._dato

            actual = actual._siguiente

        return None 

    def asignar_siguiente(self) -> Optional[Pedido]:
        """Asignamos el siguiente pedido pendiente."""

        if self._cola.esta_vacia():
            return None

        pedido = self._cola.desencolar()

        operacion = Operacion(
            "asignar", pedido, pedido.estado
        )

        self._operaciones.apilar(operacion)

        pedido.estado = EstadoPedido.ASIGNADO

        return pedido
    
    def cancelar_pedido(self, id_pedido: int) -> bool:
        """cancelamos un pedido."""

        pedido = self.buscar_pedido(id_pedido)

        if pedido is None:
            return False

        if pedido.estado == EstadoPedido.CANCELADO:
            return False
        
        if pedido.estado == EstadoPedido.ENTREGADO:
            return False

        operacion = Operacion(
            "cancelar", pedido, pedido.estado
        )
        self._operaciones.apilar(operacion)

        pedido.estado = EstadoPedido.CANCELADO

        self._reconstruir_cola()
        return True
#
    def entregar_pedido(self, id_pedido: int) -> bool:
        """Cambiamos el estado de un pedido a entregado."""

        pedido = self.buscar_pedido(id_pedido)

        if pedido is None:
            return False

        if pedido.estado != EstadoPedido.ASIGNADO:
            return False

        operacion = Operacion(
            "entregar", pedido, pedido.estado
        )

        self._operaciones.apilar(operacion)

        pedido.estado = EstadoPedido.ENTREGADO

        return True
#
    
    def deshacer(self) -> Optional[Operacion]:
        """Deshacemos la ultima operacion."""

        if self._operaciones.esta_vacia():
            return None

        operacion = self._operaciones.desapilar()
        pedido = operacion.dato_afectado

        if operacion.tipo == "crear":

            Cliente = self._clientes.buscar(           
                pedido.codigo_cliente
            )

            if Cliente is not None:
                Cliente.historial.eliminar(pedido)

            self._pedidos.eliminar(pedido)

        else:
            pedido.estado = operacion.estado_anterior

        self._reconstruir_cola()
        return Operacion

    def _reconstruir_cola(self) -> None:
        """Reconstruimos la cola con los pedidos en espera."""

        self._cola = ColaPrioridad[Pedido]()
        actual = self._pedidos._cabeza

        while actual is not None:
            pedido = actual._dato

            if pedido.estado == EstadoPedido.EN_ESPERA:
                self._cola.encolar(pedido, pedido.urgente)

            actual = actual._siguiente

    def mostrar_cola(self) -> None:
        """Mostramos los pedidos en orden de priorridad."""

        if self._cola.esta_vacia():
            print("No hay pedidos en espera.")
            return

        print("\nPedidos urgentes:")
        self._mostrar_prioridad(True)

        print("\nPedidos normales:")
        self._mostrar_prioridad(False)

    def _mostrar_prioridad(self, urgente: bool) -> None:
        """Mostramos los pedidos de una prioridad."""

        actual = self._pedidos._cabeza

        while actual is not None:
            pedido = actual._dato

            if pedido.estado == EstadoPedido.EN_ESPERA:
                if pedido.urgente == urgente:
                    print(pedido)

            actual = actual._siguiente

    