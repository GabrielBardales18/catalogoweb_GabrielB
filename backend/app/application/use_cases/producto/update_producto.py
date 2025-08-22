class UpdateProductoUseCase:
    def __init__(self, producto_repository, categoria_repository, presentacion_repository):
        self.producto_repository = producto_repository
        self.categoria_repository = categoria_repository
        self.presentacion_repository = presentacion_repository

    def execute(self, producto_id: int, nombre: str, descripcion: str, categoria_id: int, presentacion_id: int):
        producto = self.producto_repository.get_by_id(producto_id)
        if not producto:
            raise ValueError("Producto no encontrado.")

        # Validar nombre duplicado
        existente = self.producto_repository.get_by_nombre(nombre)
        if existente and existente.id != producto_id:
            raise ValueError("Ya existe otro producto con ese nombre.")

        # Validar categoría
        if not self.categoria_repository.get_by_id(categoria_id):
            raise ValueError("La categoría no existe.")

        # Validar presentación
        if not self.presentacion_repository.get_by_id(presentacion_id):
            raise ValueError("La presentación no existe.")

        producto.nombre = nombre
        producto.descripcion = descripcion
        producto.categoria_id = categoria_id
        producto.presentacion_id = presentacion_id

        return self.producto_repository.update(producto)
