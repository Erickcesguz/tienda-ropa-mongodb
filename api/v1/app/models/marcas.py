
from app import mongo
from bson import ObjectId


class Marca:

    @staticmethod
    def obtener_todas():
        marcas = mongo.db.marcas.find()
        resultado = []

        for marca in marcas:
            marca["_id"] = str(marca["_id"])
            resultado.append(marca)

        return resultado

    @staticmethod
    def obtener_por_id(id):
        marca = mongo.db.marcas.find_one({
            "_id": ObjectId(id)
        })

        if marca:
            marca["_id"] = str(marca["_id"])

        return marca

    @staticmethod
    def crear(datos):
        nueva_marca = {
            "nombre": datos["nombre"],
            "pais_origen": datos["pais_origen"],
            "sitio_web": datos["sitio_web"]
        }

        resultado = mongo.db.marcas.insert_one(nueva_marca)

        return str(resultado.inserted_id)

    @staticmethod
    def actualizar(id, datos):
        campos = {}

        for campo in ["nombre", "pais_origen", "sitio_web"]:
            if campo in datos:
                campos[campo] = datos[campo]

        if not campos:
            return False

        resultado = mongo.db.marcas.update_one(
            {"_id": ObjectId(id)},
            {"$set": campos}
        )

        return resultado.modified_count > 0

    @staticmethod
    def eliminar(id):
        resultado = mongo.db.marcas.delete_one({
            "_id": ObjectId(id)
        })

        return resultado.deleted_count > 0
