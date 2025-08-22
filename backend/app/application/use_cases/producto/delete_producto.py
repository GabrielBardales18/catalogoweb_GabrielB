class DeleteProductoUseCase:
    def __init__(self, producto_repository):
        self.producto_repository = producto_repository

    def execute(self, producto_id: int):
        producto = self.producto_repository.get_by_id(producto_id)
        if not producto:
            raise ValueError("Producto no encontrado.")

        self.producto_repository.delete(producto)
        return True
