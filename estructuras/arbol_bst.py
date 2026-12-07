from typing  import TypeVar, Generic, Optional
from estructuras.cola import  Cola 
from estructuras.lista_enlazada import ListaEnlazada

T = TypeVar("T")

class NodoBST(Generic[T]):
    """Representamos un nodo del arbol binario."""

    def __init__(self, dato:T) -> None:
        """inicializamos el nodo."""

        self._dato: T = dato
        self._izquierdo: Optional[NodoBST[T]] = None
        self._derecho: Optional[NodoBST[T]] = None 


class ArbolBST(Generic[T]):
    """Representamos un arbol binario de busqueda."""

    def __init__(self) -> None:
        """iniciamos un arbol vacio."""

        self._raiz: Optional[NodoBST[T]] = None

    def esta_vacio(self) -> bool:
        """comprobamos si el arbol esta vacio."""

        return self._raiz is None

    def insertar(self,dato: T) -> bool:
        """insertamos un elemento en el arbol."""

        nuevo = NodoBST(dato)

        if self.esta_vacio():
            self._raiz = nuevo
            return True

        actual = self._raiz

        while actual is not None:

            if dato == actual._dato:
                return False

            if dato < actual._dato:

                if actual._izquierdo is None:
                    actual._izquierdo = nuevo
                    return True

                actual = actual._izquierdo

            else:
                if actual._derecho is None:
                    actual._derecho = nuevo
                    return True

                actual = actual._derecho

        return False

    def buscar(self, dato: T) -> Optional[T]:
        """Buscamos un elemento dentro del arbol."""

        actual = self._raiz

        while actual is not None:

            if dato == actual._dato:
               return actual._dato 
        
            if dato < actual._dato:
                actual = actual._izquierdo

            else:
                actual = actual._derecho

        return None

    def minimo(self) -> Optional[T]:
        """Encontramos el elemento menor del arbol."""

        if self.esta_vacio():
            return None

        actual = self._raiz


        while actual._izquierdo is not None:
            actual = actual._izquierdo

        return actual._dato

    def maximo(self) -> Optional[T]:
        """Encontramos el elemento mayor del arbol."""

        if self.esta_vacio():
            return None

        actual = self._raiz

        while actual._derecho is not None:
            actual = actual._derecho

        return actual._dato

    def eliminar(self, dato:T) -> bool:
        """eliminamos un elemento del arbol."""
        if self.buscar(dato) is None:
            return False

        self._raiz = self._eliminar_recursivo(
            self._raiz, dato
        )

        return True

    def _eliminar_recursivo(
        self,
        nodo: Optional[NodoBST[T]],
        dato: T
    ) -> Optional [NodoBST[T]]:
        """Eliminamos un nodo de forma recursiva."""

        #Caso base
        if nodo is None:
            return None

        if dato < nodo._dato:

            nodo._izquierdo = self._eliminar_recursivo(
                nodo._izquierdo, dato
        )

        elif nodo._dato < dato:

            nodo._derecho = self._eliminar_recursivo(
                nodo._derecho, dato
        )

        else:

            #caso 1: nodo sin hijos
            if nodo._izquierdo is None and nodo._derecho is None:
                return None

            #caso 2: nodo con un hijo
            if nodo._izquierdo is None:
                return nodo._derecho

            if nodo._derecho is None:
                return nodo._izquierdo

            #caso 3: nodo con dos hijos
            sucesor = nodo._derecho

            while sucesor._izquierdo is not None:
                sucesor = sucesor._izquierdo

            nodo._dato = sucesor._dato

            nodo._derecho = self._eliminar_recursivo(
                nodo._derecho, sucesor._dato
            )
        return nodo

    def altura(self) -> int:
        """calculamos la altura del arbol."""

        return self._altura_recursiva(self._raiz)

    def _altura_recursiva(
        self, nodo: Optional[NodoBST[T]]
) -> int:
        """calculamos la altura de forma recursiva."""

        #caso base 
        if nodo is None:
            return -1

        #caso recursivo
        izquierda = self._altura_recursiva(nodo._izquierdo)
        derecha = self._altura_recursiva(nodo._derecho)
            
        if izquierda > derecha:
            return izquierda +1

        return derecha +1

    def contar_nodos(self) -> int:
        """contamos todos los nodos del arbol."""

        return self._contar_nodos(self._raiz)

    def _contar_nodos(
        self, nodo: Optional[NodoBST[T]]
    ) -> int:
        """contamos los nodos de forma recursiva."""

        # caso base 
        if nodo is None:
            return 0

        #caso recursivo
        return (
        1
        + self._contar_nodos(nodo._izquierdo)
        + self._contar_nodos(nodo._derecho)
        )

    def contar_hojas(self) -> int:
        """contamos las hojas del arbol."""

        return self._contar_hojas(self._raiz)

    def _contar_hojas(
        self, nodo: Optional[NodoBST[T]] ) -> int:
        """contamos las hojas de forma recursiva."""

        #caso base: no existe nodo
        if nodo is None:
            return 0

        #caso base: encontramos un hoja  
        if nodo._izquierdo is None and nodo._derecho is None:
            return 1 

        #caso recursivo
        return (
            self._contar_hojas(nodo._izquierdo)
            +self._contar_hojas(nodo._derecho))

    def inorden(self) -> ListaEnlazada[T]:
        """realizamos el recorrido en inorden."""

        resultado = ListaEnlazada[T]()

        self._inorden(self._raiz, resultado)

        return resultado

    def _inorden(
        self,
        nodo: Optional[NodoBST[T]],
        resultado: ListaEnlazada[T]
    ) -> None:
        """Recorremos izquierda, raiz y derecha."""

        if nodo is None:
            return

        self._inorden(nodo._izquierdo, resultado)

        resultado.insertar_final(nodo._dato)

        self._inorden(nodo._derecho, resultado)

    def preorden(self) -> ListaEnlazada[T]:
        """"realizamos el recorrido en preorden."""

        resultado = ListaEnlazada[T]()

        self._preorden(self._raiz, resultado)

        return resultado

    def _preorden(
        self,
        nodo: Optional[NodoBST[T]],
        resultado: ListaEnlazada[T]
    ) -> None:
        """recorremos la raiz (izquierda y derecha)."""

        if nodo is None:
            return

        resultado.insertar_final(nodo._dato)

        self._preorden(nodo._izquierdo, resultado)

        self._preorden(nodo._derecho, resultado)

    def postorden(self) -> ListaEnlazada[T]:
        """realizamos el recorrido en postorden."""

        resultado = ListaEnlazada[T]()

        self._postorden(self._raiz, resultado)

        return resultado

    def _postorden(
        self,
        nodo: Optional[NodoBST[T]],
        resultado: ListaEnlazada[T]
    ) -> None:
        """recorremos izquierda, derecha y raiz."""
        if nodo is None:
            return

        self._postorden(nodo._izquierdo, resultado)
        self._postorden(nodo._derecho, resultado)
        resultado.insertar_final(nodo._dato)

    def por_niveles(self) -> ListaEnlazada[T]:
        """recorremos el arbol por niveles"""

        resultado = ListaEnlazada[T]()

        if self.esta_vacio():
            return resultado

        cola = Cola[NodoBST[T]]()

        cola.encolar(self._raiz)

        while not cola.esta_vacia():

            actual = cola.desencolar()

            resultado.insertar_final(actual._dato)

            if actual._izquierdo is not None:
                cola.encolar(actual._izquierdo)

            if actual ._derecho is not None:
                cola.encolar(actual._derecho)

        return resultado