from typing import TypeVar, Generic
from estructuras.cola import Cola

T= TypeVar("T")

class ColaPrioridad(Generic[T]):
    """Representa una cola con 2 niveles de prioridad"""

    def __init__(self) -> None:
        """Inicializamos las 2 colas."""
        self._urgentes = Cola[T]()
        self._normales = Cola[T]()

    def encolar(self, dato : T, urgente : bool = False) -> None:
        """Agregamos un elemento segun su prioridad."""
        if urgente:
            self._urgentes.encolar(dato)

        else:
            self._normales.encolar(dato)

    def desencolar(self) -> T:
        """Retiramos primero los elementos urgentes."""
        if not self._urgentes.esta_vacia():
            return self._urgentes.desencolar()

        if not self._normales.esta_vacia():
            return self._normales.desencolar()

        raise IndexError("La cola de prioridad esta vacia.")

    def frente(self) -> T:
        """Consultamos el siguiente elemento."""
        if not self._urgentes.esta_vacia():
            return self._urgentes.frente()

        if not self._normales.esta_vacia():
            return self._normales.frente()

        raise IndexError("La cola de prioridad esta vicia")

    def esta_vacia(self) -> bool:
        """Comprobamos si ambas colas estan vacias."""
        return (self._urgentes.esta_vacia() and self._normales.esta_vacia())

    def __len__(self) -> int :
        """Devolvemos la cantidad total de elementos."""
        return len(self._urgentes) + len(self._normales)
    