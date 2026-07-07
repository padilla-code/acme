from dao.cliente_dao import ClienteDAO
from dao.pedido_dao import PedidoDAO
from modelos.cliente import Cliente
from modelos.pedido import Pedido


class ClienteControlador:
    @classmethod
    def registrar(
        cls,
        idcliente: str,
        apellidos: str,
        nombres: str,
        direccion: str,
        telefono: str
    ) -> bool:
        cliente = Cliente(idcliente, apellidos, nombres, direccion, telefono)
        return ClienteDAO.insertar(cliente) > 0

    @classmethod
    def listar(cls) -> list[Cliente]:
        return ClienteDAO.seleccionar()

    @classmethod
    def buscar(cls, idcliente: str) -> Cliente | None:
        return ClienteDAO.buscar_por_id(idcliente)

    @classmethod
    def modificar(
        cls,
        idcliente: str,
        apellidos: str,
        nombres: str,
        direccion: str,
        telefono: str
    ) -> bool:
        cliente = Cliente(idcliente, apellidos, nombres, direccion, telefono)
        return ClienteDAO.actualizar(cliente) > 0

    @classmethod
    def eliminar(cls, idcliente: str) -> bool:
        return ClienteDAO.eliminar(idcliente) > 0

    @classmethod
    def listar_pedidos_cliente(cls, idcliente: str) -> list[Pedido]:
        pedidos = PedidoDAO.seleccionar()
        return [pedido for pedido in pedidos if pedido.cliente.idcliente == idcliente]
