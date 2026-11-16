
from typing import TypeVar, Generic, Optional

T = TypeVar("T")


class Nodo(Generic[T]):
    """Representa un nodo de una lista enlazada simple."""

    def __init__(self, dato: T):
        # O(1): crea un nodo con un dato y sin siguiente nodo.
        self._dato: T = dato
        self._siguiente: Optional[Nodo[T]] = None


class NodoDoble(Generic[T]):
    """Representa un nodo de una lista doblemente enlazada."""

    def __init__(self, dato: T):
        # O(1): crea un nodo con referencias anterior y siguiente.
        self._dato: T = dato
        self._siguiente: Optional[NodoDoble[T]] = None
        self._anterior: Optional[NodoDoble[T]] = None
