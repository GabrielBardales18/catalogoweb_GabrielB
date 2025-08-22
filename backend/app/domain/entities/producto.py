from dataclasses import dataclass
from typing import Optional
from datetime import datetime
from decimal import Decimal

@dataclass
class Producto:
    id: Optional[int]
    nombre: str
    precio: Decimal
    categoria_id: int
    presentacion_id: int
    activo: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
