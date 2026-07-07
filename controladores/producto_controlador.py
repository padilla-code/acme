from dao.categoria_dao import CategoriaDAO
from dao.producto_dao import ProductoDAO
from modelos.producto import Producto


class ProductoControlador:
    @classmethod
    def registrar(
        cls,
        idproducto: str,
        descripcion: str,
        precio: float,
        stock: int,
        idcategoria: str
    ) -> bool:
        categoria = CategoriaDAO.buscar_por_id(idcategoria)

        if categoria is None:
            print("No existe la categoría indicada.")
            return False

        producto = Producto(idproducto, descripcion, precio, stock, categoria)
        return ProductoDAO.insertar(producto) > 0

    @classmethod
    def listar(cls) -> list[Producto]:
        return ProductoDAO.seleccionar()

    @classmethod
    def buscar(cls, idproducto: str) -> Producto | None:
        return ProductoDAO.buscar_por_id(idproducto)

    @classmethod
    def modificar(
        cls,
        idproducto: str,
        descripcion: str,
        precio: float,
        stock: int,
        idcategoria: str
    ) -> bool:
        categoria = CategoriaDAO.buscar_por_id(idcategoria)

        if categoria is None:
            print("No existe la categoría indicada.")
            return False

        producto = Producto(idproducto, descripcion, precio, stock, categoria)
        return ProductoDAO.actualizar(producto) > 0

    @classmethod
    def eliminar(cls, idproducto: str) -> bool:
        return ProductoDAO.eliminar(idproducto) > 0

    @classmethod
    def listar_stock_bajo(cls, stock_maximo: int) -> list[Producto]:
        return ProductoDAO.listar_stock_bajo(stock_maximo)

    @classmethod
    def listar_por_categoria(cls, idcategoria: str) -> list[Producto]:
        return ProductoDAO.listar_por_categoria(idcategoria)
