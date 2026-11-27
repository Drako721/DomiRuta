from typing import TypeVar, Optional 
from estructuras.nodo import Nodo 
from modelo.pedido import Pedido

T = TypeVar("T")

def sumar_valores(nodo: Optional[Nodo[Pedido]]) ->float:
    """ sumamos los valores de todos los pedidos."""
#recursion lineal

#caso base: no quedan nodos.
    if nodo is None:
        return 0.0
    #caso recursivo sumar el valor actual y los siguientes.
def contar_urgentes (nodo:Optional [Nodo[Pedido]]) -> int:
        """"contamos los pedidos urgentes."""
        #recursion lineal.

        #Caso base nop quedan nodos.
        if nodo is None:
            return 0

        cantidad = 0 
        if nodo._dato.urgente:
            cantidad = 1

    #caso recursivo: contar los siguientes pedidos.
        return cantidad + contar_urgentes(nodo._siguiente)

def buscar_recursivo(nodo: Optional[Nodo[T]], dato: T) -> bool:
    #recursion de cola.

    #caso base llegamos al final 

    if nodo is None:
        return False

    #caso base: encontramos el dato.
    if nodo._dato == dato:
        return True

    #caso recursivo: buscar en el siguiente nodo.
    return buscar_recursivo(nodo._siguiente, dato)

def invertir_lista(nodo: Optional[Nodo[T]]) -> Optional[Nodo[T]]:
    """Invertimos una lista enlazada."""

    #recursion lineal.

    #caso base: lista vacia o ultimo nodo.
    if nodo is None or nodo._siguiente is None:
        return nodo

    #caso recursivo: invertir los siguientes nodos.
    nueva_cabeza = invertir_lista(nodo._siguiente)

    nodo._siguiente._siguiente = nodo 
    nodo._siguiente = None 

    return nueva_cabeza