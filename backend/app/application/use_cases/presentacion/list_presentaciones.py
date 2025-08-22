class ListPresentacionesUseCase:
    def __init__(self, presentacion_repository):
        self.presentacion_repository = presentacion_repository

    def execute(self, page: int = 1, size: int = 10, q: str = None):
        return self.presentacion_repository.list(page=page, size=size, q=q)
