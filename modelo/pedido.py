from enum import Enum

class EstadoPedido(Enum):

    PENDIENTE = "Pendiente"
    Asiganado = "Asignado"
    COMPLETADO = "Completado"
    CANCELADO =  "Cancelado" 
class Pedido: 
  """ Representa un pedido  de Domiruta"""
  def __init__(self,id: int,codigo_cliente: int,
                descripcion: str,valor: float,
                barrio_destino: str, urgente: bool) -> None:

            """Inicializamos los datos del pedido."""
            self.id = id
            self.codigo_cliente = codigo_cliente
            self.descripcion = descripcion
            self.valor = valor
            self.barrio_destino = barrio_destino
            self.urgente = urgente
            self.estado = EstadoPedido.PENDIENTE
  def __str__(self) -> str :
      """Mostramos la iinformacion del pedido."""
      return f"{self.id} - {self.descripcion} - ${self.valor} - {self.estado.value}"

            