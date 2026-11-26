from typing import TypeVar, Generic, Optional
from estructuras.nodo import Nodo

T = TypeVar("T")


class ListaEnlazada(Generic[T]):
    """Implementamos una lista enlazada simple."""

    def __init__(self) -> None:
        """Iniciar una lista vacía."""
        self._cabeza: Optional[Nodo[T]] = None
        self._cola: Optional[Nodo[T]] = None
        self._tamano = 0

    def esta_vacia(self) -> bool:
        """Indicamos si la lista está vacía."""
        return self._tamano == 0

    def insertar_inicio(self, dato: T) -> None:
        """Insertamos un elemento al inicio."""
        nuevo = Nodo(dato)
        nuevo._siguiente = self._cabeza
        self._cabeza = nuevo

        if self._cola is None:
            self._cola = nuevo

        self._tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Insertamos un elemento al final."""
        nuevo = Nodo(dato)

        if self._cabeza is None:
            self._cabeza = nuevo
            self._cola = nuevo
        else:
            self._cola._siguiente = nuevo
            self._cola = nuevo

        self._tamano += 1

    def insertar_en(self, posicion: int, dato: T) -> bool:
        """Insertamos un elemento en una posición determinada."""
        if posicion < 0 or posicion > self._tamano:
            return False

        if posicion == 0:
            self.insertar_inicio(dato)
            return True

        if posicion == self._tamano:
            self.insertar_final(dato)
            return True

        nuevo = Nodo(dato)
        actual = self._cabeza

        for _ in range(posicion - 1):
            actual = actual._siguiente

        nuevo._siguiente = actual._siguiente
        actual._siguiente = nuevo
        self._tamano += 1

        return True

    def buscar(self, dato: T) -> int:
        """Devolvemos la posición del dato o -1."""
        actual = self._cabeza
        posicion = 0

        while actual is not None:
            if actual._dato == dato:
                return posicion

            actual = actual._siguiente
            posicion += 1

        return -1

    def obtener(self, posicion: int) -> T:
        """Obtenemos el dato ubicado en una posición."""
        if posicion < 0 or posicion >= self._tamano:
            raise IndexError("Posición fuera de rango")

        actual = self._cabeza

        for _ in range(posicion):
            actual = actual._siguiente

        return actual._dato

    def eliminar(self, dato: T) -> bool:
        """Eliminamos la primera aparición de un dato."""
        actual = self._cabeza
        anterior = None

        while actual is not None:
            if actual._dato == dato:
                if anterior is None:
                    self._cabeza = actual._siguiente
                else:
                    anterior._siguiente = actual._siguiente

                if actual == self._cola:
                    self._cola = anterior

                self._tamano -= 1
                return True

            anterior = actual
            actual = actual._siguiente

        return False

    def __len__(self) -> int:
        """Devolvemos la cantidad de elementos."""
        return self._tamano

    def __str__(self) -> str:
        """Representamos los elementos de la lista."""
        resultado = ""
        actual = self._cabeza

        while actual is not None:
            resultado += str(actual._dato)

            if actual._siguiente is not None:
                resultado += " -> "

            actual = actual._siguiente

        return resultado