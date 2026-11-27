from estructuras.lista_enlazada import ListaEnlazada

class Cliente:
    """Representamos un cliente de DomiRuta."""

    def __init__(self, codigo:int, nombre: str, telefono: str, barrio: str) ->None:
        """Incializamos los datos del cliente."""
        self.codigo = codigo
        self.nombre= nombre
        self.telefono = telefono
        self.barrio = barrio
        self.historial = ListaEnlazada()

    def __str__(self) -> str:
        """Mostramos la informacion del cliente. """
        return f"{self.codigo} - {self.nombre} - {self.telefono} - {self.barrio}"
    