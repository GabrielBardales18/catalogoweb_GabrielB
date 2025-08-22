class ListProductosUseCase:
    def __init__(self, producto_repository):
        self.producto_repository = producto_repository

    def execute(self, page: int = 1, size: int = 10, q: str = None):
        return self.producto_repository.list(page=page, size=size, q=q)
