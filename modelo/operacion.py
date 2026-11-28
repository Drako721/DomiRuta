from typing import Optional
from modelo.pedido import Pedido, EstadoPedido


class Operacion:
    """Representa una operacion realizada en DomiRuta."""

    def __init__(self, tipo: str, dato_afectado: Pedido,
                 estado_anterior: Optional[EstadoPedido] = None) -> None:
        """Inicializamos los datos de la operacion."""
        self.tipo = tipo
        self.dato_afectado = dato_afectado
        self.estado_anterior = estado_anterior

    def __str__(self) -> str:
        """Mostramos la informacion de la operacion."""
        return f"{self.tipo} - Pedido {self.dato_afectado.id}"