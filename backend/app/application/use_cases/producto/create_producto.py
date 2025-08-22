from app.domain.entities.producto import Producto


class CreateProductoUseCase:
    def __init__(self, producto_repository, categoria_repository, presentacion_repository):
        self.producto_repository = producto_repository
        self.categoria_repository = categoria_repository
        self.presentacion_repository = presentacion_repository

    def execute(self, nombre: str, descripcion: str, categoria_id: int, presentacion_id: int) -> Producto:
        # Verificar duplicado
        existente = self.producto_repository.get_by_nombre(nombre)
        if existente:
            raise ValueError("Ya existe un producto con ese nombre.")

        # Verificar existencia de categoría
        categoria = self.categoria_repository.get_by_id(categoria_id)
        if not categoria:
            raise ValueError("La categoría no existe.")

        # Verificar existencia de presentación
        presentacion = self.presentacion_repository.get_by_id(presentacion_id)
        if not presentacion:
            raise ValueError("La presentación no existe.")

        producto = Producto(
            nombre=nombre,
            descripcion=descripcion,
            categoria_id=categoria_id,
            presentacion_id=presentacion_id
        )

        return self.producto_repository.add(producto)
