

from app import mongo
from bson import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime


class Usuario:

    @staticmethod
    def obtener_todos():
        usuarios = mongo.db.usuarios.find(
            {},
            {"password": 0}
        )

        resultado = []

        for usuario in usuarios:
            usuario["_id"] = str(usuario["_id"])
            resultado.append(usuario)

        return resultado

    @staticmethod
    def obtener_por_id(id):
        usuario = mongo.db.usuarios.find_one(
            {"_id": ObjectId(id)},
            {"password": 0}
        )

        if usuario:
            usuario["_id"] = str(usuario["_id"])

        return usuario

    @staticmethod
    def autenticar(username, password):
        usuario = mongo.db.usuarios.find_one({
            "username": username
        })

        if not usuario:
            return None

        password_guardada = usuario.get("password", "")

        # Verificar contraseña con hash
        if password_guardada.startswith(("scrypt:", "pbkdf2:")):
            contraseña_correcta = check_password_hash(
                password_guardada,
                password
            )

        else:
            # Compatibilidad con usuarios antiguos
            contraseña_correcta = password_guardada == password

            # Actualizar contraseña antigua a hash
            if contraseña_correcta:
                mongo.db.usuarios.update_one(
                    {"_id": usuario["_id"]},
                    {
                        "$set": {
                            "password": generate_password_hash(password)
                        }
                    }
                )

        if not contraseña_correcta:
            return None

        return {
            "id": str(usuario["_id"]),
            "username": usuario["username"],
            "rol": usuario["rol"]
        }

    @staticmethod
    def crear(datos):
        nuevo_usuario = {
            "username": datos["username"],
            "email": datos["email"],
            "password": generate_password_hash(datos["password"]),
            "rol": datos["rol"],
            "fecha_creacion": datetime.now()
        }

        resultado = mongo.db.usuarios.insert_one(nuevo_usuario)

        return str(resultado.inserted_id)

    @staticmethod
    def actualizar(id, datos):
        campos = {}

        for campo in ["username", "email", "rol"]:
            if campo in datos:
                campos[campo] = datos[campo]

        if "password" in datos:
            campos["password"] = generate_password_hash(
                datos["password"]
            )

        if not campos:
            return False

        resultado = mongo.db.usuarios.update_one(
            {"_id": ObjectId(id)},
            {"$set": campos}
        )

        return resultado.modified_count > 0

    @staticmethod
    def eliminar(id):
        resultado = mongo.db.usuarios.delete_one(
            {"_id": ObjectId(id)}
        )

        return resultado.deleted_count > 0
