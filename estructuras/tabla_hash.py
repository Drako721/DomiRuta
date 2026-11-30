from typing import TypeVar, Generic, Optional
from estructuras.lista_enlazada import ListaEnlazada

T= TypeVar("T")

class EntradaHash (Generic[T]):
    """Representamos una entrada en la tabla hash."""
    def __init__(self, clave:int, valor: T) -> None:
        """Inicializamos la clave y el valor."""
        self.clave = clave
        self.valor = valor

class TablaHash(Generic[T]):
    """Representamos una tabla hash con encadenamiento."""

    def __init__(self) -> None:
        """Inicializamos la tabla hash."""
        self._capacidad = 11
        self._tamano = 0
        self._tabla = [None] * self._capacidad

    def _hash(self, clave:int) -> int:
        return clave % self._capacidad

    def insertar (self,clave: int, valor: T) -> None:
        """Insertamos o actualizamos una entrada."""
        posicion = self._hash(clave)

        if self._tabla[posicion] is None:
            self._tabla[posicion] = ListaEnlazada()

        lista = self._tabla[posicion]
        actual = lista._cabeza

        while actual is not None:
            if actual._dato.clave == clave:
                actual._dato.valor = valor
                return 
            actual = actual._siguiente

        entrada = EntradaHash(clave,valor)
        lista.insertar_final(entrada)
        self._tamano += 1

        if self.factor_carga() > 0.75:
            self._redimensionar()

    def buscar(self,clave : int) -> Optional[T]:
        """Buscamos un valor mediante su clave"""
        posicion = self._hash(clave)
        lista = self._tabla[posicion]

        if lista is None:
            return None

        actual = lista._cabeza

        while actual is not None :
            if actual._dato.clave == clave:
                return actual._dato.valor

            actual = actual._siguiente 
        return None

    def eliminar(self, clave:int)-> bool:
        """Eliminamos una entrada mediante su clave"""
        posicion = self._hash(clave)
        lista = self._tabla[posicion]

        if lista is None:
            return False

        actual = lista._cabeza

        while actual is not None:
            if actual._dato.clave == clave:
                lista.eliminar(actual._dato)
                self._tamano -= 1
                return True 

            actual = actual._siguiente
        return False

    def factor_carga(self) -> float:
        """Calculamos el factor de carga"""
        return self._tamano / self._capacidad

    def __len__(self) -> int:
        """Devolvemos la cantidad de elementos."""
        return self._tamano

    def _es_primo(self, numero: int) -> bool:
        if numero < 2:
            return False

        divisor = 2

        while divisor * divisor <= numero:
            if numero % divisor == 0:
                return False

            divisor += 1

        return True 

    def _redimensionar(self) -> None:
        tabla_anterior = self._tabla
        capacidad_anterior = self._capacidad

        nueva_capacidad = self._capacidad * 2

        while not self._es_primo(nueva_capacidad):
            nueva_capacidad += 1

        self._capacidad = nueva_capacidad
        self._tabla = [None] * self._capacidad
        self._tamano = 0

        for i in range(capacidad_anterior):
            lista = tabla_anterior[i]

            if lista is not None:
                actual = lista._cabeza

                while actual is not None:
                    entrada = actual._dato
                    self.insertar(entrada.clave,entrada.valor)
                    actual = actual._siguiente 