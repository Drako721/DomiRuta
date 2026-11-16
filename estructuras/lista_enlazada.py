
from typing import TypeVar, Generic, Optional
from estructuras.nodo import Nodo

T = TypeVar("T")


class ListaEnlazada(Generic[T]):
    """Implemenentamos una lista enlazada simple."""

    def __init__(self):
        """Iniciar una lista vacía."""
        self.cabeza: Optional[Nodo[T]] = None
        self.cola: Optional[Nodo[T]] = None
        self.tamano = 0

    def esta_vacia(self) -> bool:
        """Indicamos si la lista está vacía."""
        return self.tamano == 0

    def insertar_inicio(self, dato: T) -> None:
        """Insertamos un elemento al inicio."""
        nuevo = Nodo(dato)
        nuevo._siguiente = self.cabeza
        self.cabeza = nuevo

        if self.cola is None:
            self.cola = nuevo

        self.tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Insertamos un elemento al final."""
        nuevo = Nodo(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            self.cola._siguiente = nuevo
            self.cola = nuevo

        self.tamano += 1

    def insertar_en(self, posicion: int, dato: T) -> bool:
        """Insertamos un elemento en una posición determinada."""
        if posicion < 0 or posicion > self.tamano:
            return False

        if posicion == 0:
            self.insertar_inicio(dato)
            return True

        if posicion == self.tamano:
            self.insertar_final(dato)
            return True

        nuevo = Nodo(dato)
        actual = self.cabeza

        for _ in range(posicion - 1):
            actual = actual._siguiente

        nuevo._siguiente = actual._siguiente
        actual._siguiente = nuevo
        self.tamano += 1
        return True

    def buscar(self, dato: T) -> bool:
        """Comprobamos si un dato está en la lista."""
        actual = self.cabeza

        while actual is not None:
            if actual._dato == dato:
                return True
            actual = actual._siguiente

        return False

    def obtener(self, posicion: int) -> Optional[T]:
        """Obtenemos el dato ubicado en una posición."""
        # O(n): recorre la lista hasta encontrar la posición.
        if posicion < 0 or posicion >= self.tamano:
            return None

        actual = self.cabeza

        for _ in range(posicion):
            actual = actual._siguiente

        return actual._dato

    def eliminar(self, dato: T) -> bool:
        """Eliminamos la primera aparición de un dato."""
        actual = self.cabeza
        anterior = None

        while actual is not None:
            if actual._dato == dato:
                if anterior is None:
                    self.cabeza = actual._siguiente
                else:
                    anterior._siguiente = actual._siguiente

                if actual == self.cola:
                    self.cola = anterior

                self.tamano -= 1
                return True

            anterior = actual
            actual = actual._siguiente

        return False

    def __len__(self) -> int:
        """Devolvemos  la cantidad de elementos."""
        return self.tamano

    def __str__(self) -> str:
        """Representamos los elementos de la lista."""
        resultado = ""
        actual = self.cabeza

        while actual is not None:
            resultado += str(actual._dato)

            if actual._siguiente is not None:
                resultado += " -> "

            actual = actual._siguiente

        return resultado


