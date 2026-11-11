
from flask import Flask
from flask_pymongo import PyMongo
from flask_cors import CORS
from dotenv import load_dotenv
from pathlib import Path
import os

mongo = PyMongo()


def create_app():

    # Cargar las variables del archivo .env
    ruta_env = Path(__file__).resolve().parents[1] / ".env"
    load_dotenv(dotenv_path=ruta_env, override=True)

    app = Flask(__name__)

    CORS(app, origins="*")

    # Configurar la conexión con MongoDB
    app.config["MONGO_URI"] = os.getenv("MONGO_URI")

    if not app.config["MONGO_URI"]:
        raise ValueError(
            "No se encontró MONGO_URI en el archivo .env"
        )

    mongo.init_app(app)

    # Comprobar conexión con MongoDB
    with app.app_context():
        mongo.db.command("ping")
        print("Conexión con MongoDB Atlas exitosa.")

    # Importar los controladores
    from app.controllers.usuarios import usuarios_bp
    from app.controllers.marcas import marcas_bp
    from app.controllers.prendas import prendas_bp
    from app.controllers.ventas import ventas_bp

    # Registrar las rutas de la API
    app.register_blueprint(
        usuarios_bp,
        url_prefix="/tienda/api/v1/usuarios"
    )

    app.register_blueprint(
        marcas_bp,
        url_prefix="/tienda/api/v1/marcas"
    )

    app.register_blueprint(
        prendas_bp,
        url_prefix="/tienda/api/v1/prendas"
    )

    app.register_blueprint(
        ventas_bp,
        url_prefix="/tienda/api/v1/ventas"
    )

    return app




