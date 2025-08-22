from app.domain.entities.presentacion import Presentacion


class CreatePresentacionUseCase:
    def __init__(self, presentacion_repository):
        self.presentacion_repository = presentacion_repository

    def execute(self, nombre: str, descripcion: str = None) -> Presentacion:
        # Validar duplicado
        existente = self.presentacion_repository.get_by_nombre(nombre)
        if existente:
            raise ValueError("La presentación ya existe con ese nombre.")

        presentacion = Presentacion(nombre=nombre, descripcion=descripcion)
        return self.presentacion_repository.add(presentacion)
