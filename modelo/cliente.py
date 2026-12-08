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

                                                                                                    ##
    def __lt__(self, otro: "Cliente") -> bool:
        """comparamos si el codigo de un cliente es menor."""

        return self.codigo < otro.codigo

    def __eq__(self, otro: object) -> bool:
        """comparamos si dos clientes tienen el mismo ccodigo."""

        if not isinstance(otro, Cliente):
            return False

        return self.codigo == otro.codigo
    