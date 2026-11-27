from typing import TypeVar, Optional
from estructuras.nodo import Nodo
from modelo.pedido import Pedido

T = TypeVar("T")


def sumar_valores(nodo: Optional[Nodo[Pedido]]) -> float:
    """Sumamos los valores de todos los pedidos."""
    # Recursion lineal.

    # Caso base: no quedan nodos.
    if nodo is None:
        return 0.0

    # Caso recursivo.
    return nodo._dato.valor + sumar_valores(nodo._siguiente)


def contar_urgentes(nodo: Optional[Nodo[Pedido]]) -> int:
    """Contamos los pedidos urgentes."""
    # Recursion lineal.

    # Caso base: no quedan nodos.
    if nodo is None:
        return 0

    cantidad = 0

    if nodo._dato.urgente:
        cantidad = 1

    # Caso recursivo.
    return cantidad + contar_urgentes(nodo._siguiente)


def buscar_recursivo(nodo: Optional[Nodo[T]], dato: T) -> bool:
    """Buscamos un dato de forma recursiva."""
    # Recursion de cola.

    # Caso base: llegamos al final.
    if nodo is None:
        return False

    # Caso base: encontramos el dato.
    if nodo._dato == dato:
        return True

    # Caso recursivo.
    return buscar_recursivo(nodo._siguiente, dato)


def invertir_lista(nodo: Optional[Nodo[T]]) -> Optional[Nodo[T]]:
    """Invertimos una lista enlazada."""
    # Recursion lineal.

    # Caso base: lista vacia o ultimo nodo.
    if nodo is None or nodo._siguiente is None:
        return nodo

    # Caso recursivo.
    nueva_cabeza = invertir_lista(nodo._siguiente)

    nodo._siguiente._siguiente = nodo
    nodo._siguiente = None

    return nueva_cabeza
