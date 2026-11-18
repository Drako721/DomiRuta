
from typing import TypeVar, Generic, Optional
from estructuras.nodo import NodoDoble

T = TypeVar("T")


class ListaDoble(Generic[T]):
    """Implementamos una lista doblemente enlazada."""

    def __init__(self):
        """Iniciamos una lista vacía."""
        # O(1)
        self.cabeza: Optional[NodoDoble[T]] = None
        self.cola: Optional[NodoDoble[T]] = None
        self.tamano = 0

    def esta_vacia(self) -> bool:
        """Indicamos si la lista está vacía."""
        # O(1)
        return self.tamano == 0

    def insertar_inicio(self, dato: T) -> None:
        """Insertamos un elemento al inicio."""
        # O(1)
        nuevo = NodoDoble(dato)
        nuevo._siguiente = self.cabeza

        if self.cabeza is not None:
            self.cabeza._anterior = nuevo
        else:
            self.cola = nuevo

        self.cabeza = nuevo
        self.tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Insertamos un elemento al final."""
        # O(1)
        nuevo = NodoDoble(dato)
        nuevo._anterior = self.cola

        if self.cola is not None:
            self.cola._siguiente = nuevo
        else:
            self.cabeza = nuevo

        self.cola = nuevo
        self.tamano += 1

    def imprimir_reversa(self) -> None:
        """Mostramos los elementos desde el último al primero."""
        # O(n)
        actual = self.cola

        while actual is not None:
            print(actual._dato)
            actual = actual._anterior

    def __len__(self) -> int:
        """Devolvemos la cantidad de elementos."""
        # O(1)
        return self.tamano

    def __str__(self) -> str:
        """Representamos los elementos de la lista."""
        # O(n)
        resultado = ""
        actual = self.cabeza

        while actual is not None:
            resultado += str(actual._dato)

            if actual._siguiente is not None:
                resultado += " <-> "

            actual = actual._siguiente

        return resultado
