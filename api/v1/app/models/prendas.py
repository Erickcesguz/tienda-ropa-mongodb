
from app import mongo
from bson import ObjectId


class Prenda:

    @staticmethod
    def obtener_todas():
        prendas = mongo.db.prendas.find()
        resultado = []

        for prenda in prendas:
            prenda["_id"] = str(prenda["_id"])
            resultado.append(prenda)

        return resultado

    @staticmethod
    def obtener_por_id(id):
        prenda = mongo.db.prendas.find_one({
            "_id": ObjectId(id)
        })

        if prenda:
            prenda["_id"] = str(prenda["_id"])

        return prenda

    @staticmethod
    def crear(datos):
        nueva_prenda = {
            "nombre": datos["nombre"],
            "marca": datos["marca"],
            "talla": datos["talla"],
            "precio": datos["precio"],
            "cantidad_stock": datos["cantidad_stock"]
        }

        resultado = mongo.db.prendas.insert_one(nueva_prenda)

        return str(resultado.inserted_id)

    @staticmethod
    def actualizar(id, datos):
        campos = {}

        for campo in ["nombre", "marca", "talla", "precio", "cantidad_stock"]:
            if campo in datos:
                campos[campo] = datos[campo]

        if not campos:
            return False

        resultado = mongo.db.prendas.update_one(
            {"_id": ObjectId(id)},
            {"$set": campos}
        )

        return resultado.modified_count > 0

    @staticmethod
    def eliminar(id):
        resultado = mongo.db.prendas.delete_one({
            "_id": ObjectId(id)
        })

        return resultado.deleted_count > 0
