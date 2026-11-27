from typing import TypeVar, Generic, Optional
from estructuras.nodo import Nodo

T = TypeVar('T')

class Pila(Generic[T]):
    """representamos una pila implementanda con nodos."""

    def __init__(self) -> None:
        """iniciamos una pila vacia."""
        self._cima: Optional[Nodo[T]] = None 
        self._tamaño = 0

    def apilar(self, dato: T) -> None:
        """agregamos un elemento a la cima."""
        nuevo = Nodo(dato)
        nuevo._siguiente = self._cima
        self._cima = nuevo
        self._tamaño += 1 

    def desapilar(self) -> T:
        """retiramos y devolvemos el elemento de la cima"""
        if self.esta_vacia():
            raise IndexError ("la pila esta vacia.")

        dato = self._cima._dato
        self._cima = self._cima._siguiente
        self._tamaño -= 1

        return dato

    def cima(self) -> T:
        """consultamos el elemento de la cima"""
        if self.esta_vacia():
            raise IndexError("La pila esta vacia.")

        return self._cima._dato

    def esta_vacia(self) -> bool:
        """comprobamos si la pila esta vacia."""
        return self._tamaño == 0

    def __len__(self) -> int:
        """Devolvemos la cantidad de elementos."""
        return self._tamaño