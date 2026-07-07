from dao.categoria_dao import CategoriaDAO
from dao.producto_dao import ProductoDAO
from modelos.categoria import Categoria
from modelos.producto import Producto


class CategoriaControlador:
    @classmethod
    def registrar(cls, idcategoria: str, descripcion: str) -> bool:
        categoria = Categoria(idcategoria, descripcion)
        return CategoriaDAO.insertar(categoria) > 0

    @classmethod
    def listar(cls) -> list[Categoria]:
        return CategoriaDAO.seleccionar()

    @classmethod
    def buscar(cls, idcategoria: str) -> Categoria | None:
        return CategoriaDAO.buscar_por_id(idcategoria)

    @classmethod
    def modificar(cls, idcategoria: str, descripcion: str) -> bool:
        categoria = Categoria(idcategoria, descripcion)
        return CategoriaDAO.actualizar(categoria) > 0

    @classmethod
    def eliminar(cls, idcategoria: str) -> bool:
        return CategoriaDAO.eliminar(idcategoria) > 0

    @classmethod
    def listar_productos(cls, idcategoria: str) -> list[Producto]:
        return ProductoDAO.listar_por_categoria(idcategoria)
