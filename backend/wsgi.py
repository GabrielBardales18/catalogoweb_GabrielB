import sys
import os
from flask import Flask
from flask_cors import CORS

# ------------------------------
# Asegurar que Python encuentre los paquetes
# ------------------------------
# Agregar la carpeta 'backend' al path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

# ------------------------------
# Imports de tu proyecto
# ------------------------------
from app.config import Config
from app.interface.blueprints.auth_bp import auth_bp
from app.interface.blueprints.categoria_bp import categoria_bp
from app.interface.blueprints.presentacion_bp import presentacion_bp
from app.interface.blueprints.producto_bp import producto_bp

# ------------------------------
# Inicializar Flask
# ------------------------------
app = Flask(__name__)
app.config.from_object(Config)

# Habilitar CORS
CORS(app, origins=Config.CORS_ORIGINS)

# ------------------------------
# Registrar Blueprints
# ------------------------------
app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(categoria_bp, url_prefix="/api/categorias")
app.register_blueprint(presentacion_bp, url_prefix="/api/presentaciones")
app.register_blueprint(producto_bp, url_prefix="/api/productos")

# ------------------------------
# Ruta raíz pública (opcional)
# ------------------------------
@app.route("/")
def home():
    return {"message": "API del catálogo web funcionando"}

# ------------------------------
# Ejecutar servidor
# ------------------------------
if __name__ == "__main__":
    app.run(debug=Config.DEBUG)
