from typing import TypeVar, Generic, Optional
from estructuras.nodo import  Nodo

T = TypeVar("T")

class Cola(Generic[T]):
    """Representa una cola implementada con nodos."""

    def __init__(self) -> None:
        """inicializamos una cola vacia"""
        self._frente: Optional[Nodo[T]] = None
        self._final: Optional[Nodo[T]] = None 
        self._tamaño = 0

    def encolar(self, dato : T) -> None:
        """agregamos un elemento al final."""
        nuevo = Nodo(dato)

        if self.esta_vacia():
            self._frente = nuevo
            self._final = nuevo
        else:
            self._final._siguiente = nuevo
            self._final = nuevo

        self._tamaño += 1 

    def desencolar(self) -> T:

        """retiramos el primer elemento de la cola."""
        if self.esta_vacia():
            raise IndexError("La cola esta vacia.")
        
        dato = self._frente._dato
        self._frente = self._frente._siguiente
        self._tamaño -= 1

        if self.esta_vacia():
            self._final = None

        return dato 

    def frente(self) -> T:
        """consultamos el primer elemento de la cola."""
        if self.esta_vacia():
            raise IndexError("La cola esta vacia.")

        return self._frente._dato

    def esta_vacia(self) -> bool:
        """comprobamos si la cola esta vacia."""
        return self._tamaño == 0

    def __len__(self) -> int:
        """Devolvemos la cantidad de elementos."""
        return self._tamaño
    