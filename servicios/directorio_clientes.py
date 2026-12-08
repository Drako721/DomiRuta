from estructuras.arbol_bst import ArbolBST, NodoBST
from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from typing import Optional

class DirectorioClientes:
    """Administramos los clientes mediante un arbol BST."""

    def __init__(self) -> None:
        """inicializamos el directorio clientes."""

        self._arbol = ArbolBST[Cliente]()

    def registrar_cliente(self, cliente: Cliente) -> bool:
        """registramos un cliente en directorio."""

        return self._arbol.insertar(cliente)

    def reporte_ordenado(self) -> ListaEnlazada[Cliente]:
        """obtenemos los clientes ordenamos por codigo."""

        return self._arbol.inorden()

    def reporte_rango(
        self, minimo: int, maximo: int
    ) -> ListaEnlazada[Cliente]:
        """obtenemos los clientes dentro de un rango."""

        resultado = ListaEnlazada[Cliente]()

        if minimo > maximo:
            return resultado

        self._buscar_rango(
            self._arbol._raiz,
            minimo,
            maximo,
            resultado)
        
        return resultado

    def _buscar_rango(
        self,
        nodo: Optional[NodoBST[Cliente]],
        minimo: int,
        maximo: int,
        resultado: ListaEnlazada[Cliente]
    ) -> None:
        """buscamos clientes por rango de forma recursiva."""

        #caso base 
        if nodo is None:
            return

        codigo = nodo._dato.codigo

        #buscamos por la izquierda
        if codigo > minimo:
            self._buscar_rango(
                nodo._izquierdo,
                minimo,
                maximo,
                resultado
            )
        #comprobamos si pertenece al rango
        if minimo <= codigo <= maximo:
            resultado.insertar_final(nodo._dato)

        #buscamos por la derecha
        if codigo < maximo:
            self._buscar_rango(
                nodo._derecho,
                minimo, maximo,
                resultado
            )

    def esta_vacio(self) -> bool:
        """comprobamos si el directorio esta vacio."""

        return self._arbol.esta_vacio()

    def cantidad_clientes(self) -> int:
        """contamos los clientes registrados."""

        return self._arbol.contar_nodos()

