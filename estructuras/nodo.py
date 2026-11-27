from typing import TypeVar, Generic, Optional

T = TypeVar("T")


class Nodo(Generic[T]):
    """Representa un nodo de una lista enlazada simple."""

    def __init__(self, dato: T) -> None:
        """Inicializamos el nodo."""
        self._dato: T = dato
        self._siguiente: Optional[Nodo[T]] = None