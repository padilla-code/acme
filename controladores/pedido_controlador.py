from dao.cliente_dao import ClienteDAO
from dao.pedido_dao import PedidoDAO
from dao.producto_dao import ProductoDAO
from modelos.pedido import Pedido


class PedidoControlador:
    @classmethod
    def crear_pedido(cls, idpedido: str, fecha: str, idcliente: str) -> Pedido | None:
        cliente = ClienteDAO.buscar_por_id(idcliente)

        if cliente is None:
            print("No existe el cliente indicado.")
            return None

        return Pedido(idpedido, fecha, cliente)

    @classmethod
    def agregar_producto(cls, pedido: Pedido, idproducto: str, cantidad: int) -> bool:
        producto = ProductoDAO.buscar_por_id(idproducto)

        if producto is None:
            print("No existe el producto indicado.")
            return False

        detalles_antes = len(pedido.detalles)
        pedido.agregar_producto(producto, cantidad)
        return len(pedido.detalles) > detalles_antes

    @classmethod
    def registrar_pedido(cls, pedido: Pedido) -> bool:
        if len(pedido.detalles) == 0:
            print("No se puede registrar un pedido sin productos.")
            return False

        return PedidoDAO.registrar_pedido(pedido)

    @classmethod
    def listar(cls) -> list[Pedido]:
        return PedidoDAO.seleccionar()

    @classmethod
    def buscar(cls, idpedido: str) -> Pedido | None:
        return PedidoDAO.buscar_por_id(idpedido)

    @classmethod
    def eliminar(cls, idpedido: str) -> bool:
        return PedidoDAO.eliminar(idpedido)
