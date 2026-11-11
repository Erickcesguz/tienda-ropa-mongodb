
from app import mongo
from bson import ObjectId


class Venta:

    @staticmethod
    def obtener_todas():
        ventas = mongo.db.ventas.find()
        resultado = []

        for venta in ventas:
            venta["_id"] = str(venta["_id"])
            resultado.append(venta)

        return resultado

    @staticmethod
    def obtener_por_id(id):
        venta = mongo.db.ventas.find_one({
            "_id": ObjectId(id)
        })

        if venta:
            venta["_id"] = str(venta["_id"])

        return venta

    @staticmethod
    def crear(datos):
        nueva_venta = {
            "prenda": {
                "nombre": datos["prenda"]["nombre"]
            },
            "fecha_venta": datos["fecha_venta"],
            "cantidad": datos["cantidad"],
            "total": datos["total"],
            "usuario": {
                "username": datos["usuario"]["username"]
            }
        }

        resultado = mongo.db.ventas.insert_one(nueva_venta)

        return str(resultado.inserted_id)

    @staticmethod
    def actualizar(id, datos):
        campos = {}

        if "prenda" in datos:
            campos["prenda"] = {
                "nombre": datos["prenda"]["nombre"]
            }

        for campo in ["fecha_venta", "cantidad", "total"]:
            if campo in datos:
                campos[campo] = datos[campo]

        if "usuario" in datos:
            campos["usuario"] = {
                "username": datos["usuario"]["username"]
            }

        if not campos:
            return False

        resultado = mongo.db.ventas.update_one(
            {"_id": ObjectId(id)},
            {"$set": campos}
        )

        return resultado.modified_count > 0

    @staticmethod
    def eliminar(id):
        resultado = mongo.db.ventas.delete_one({
            "_id": ObjectId(id)
        })

        return resultado.deleted_count > 0

    @staticmethod
    def marcas_con_ventas():
        pipeline = [
            {
                "$lookup": {
                    "from": "prendas",
                    "localField": "prenda.nombre",
                    "foreignField": "nombre",
                    "as": "detalle_prenda"
                }
            },
            {
                "$unwind": "$detalle_prenda"
            },
            {
                "$group": {
                    "_id": "$detalle_prenda.marca"
                }
            },
            {
                "$lookup": {
                    "from": "marcas",
                    "localField": "_id",
                    "foreignField": "nombre",
                    "as": "detalle_marca"
                }
            },
            {
                "$unwind": "$detalle_marca"
            },
            {
                "$project": {
                    "_id": 0,
                    "nombre": "$detalle_marca.nombre",
                    "pais_origen": "$detalle_marca.pais_origen",
                    "sitio_web": "$detalle_marca.sitio_web"
                }
            }
        ]

        resultado = mongo.db.ventas.aggregate(pipeline)
        return list(resultado)

    @staticmethod
    def prendas_vendidas_stock():
        pipeline = [
            {
                "$group": {
                    "_id": "$prenda.nombre",
                    "cantidad_vendida": {"$sum": "$cantidad"}
                }
            },
            {
                "$lookup": {
                    "from": "prendas",
                    "localField": "_id",
                    "foreignField": "nombre",
                    "as": "detalle_prenda"
                }
            },
            {"$unwind": "$detalle_prenda"},
            {
                "$project": {
                    "_id": 0,
                    "nombre": "$_id",
                    "cantidad_vendida": 1,
                    "stock_restante": "$detalle_prenda.cantidad_stock"
                }
            },
            {"$sort": {"cantidad_vendida": -1}}
        ]

        resultado = mongo.db.ventas.aggregate(pipeline)
        return list(resultado)

    @staticmethod
    def top_5_marcas_mas_vendidas():
        pipeline = [
            {
                "$lookup": {
                    "from": "prendas",
                    "localField": "prenda.nombre",
                    "foreignField": "nombre",
                    "as": "detalle_prenda"
                }
            },
            {"$unwind": "$detalle_prenda"},
            {
                "$group": {
                    "_id": "$detalle_prenda.marca",
                    "cantidad_vendida": {"$sum": "$cantidad"}
                }
            },
            {
                "$sort": {
                    "cantidad_vendida": -1
                }
            },
            {"$limit": 5},
            {
                "$project": {
                    "_id": 0,
                    "marca": "$_id",
                    "cantidad_vendida": 1
                }
            }
        ]

        resultado = mongo.db.ventas.aggregate(pipeline)
        return list(resultado)