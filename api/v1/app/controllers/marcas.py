
from flask import Blueprint, request, jsonify
from app.models.marcas import Marca
from bson.errors import InvalidId

marcas_bp = Blueprint("marcas", __name__)


# Consultar todas las marcas
@marcas_bp.route("/", methods=["GET"])
def obtener_marcas():
    marcas = Marca.obtener_todas()
    return jsonify(marcas), 200


# Consultar una marca por ID
@marcas_bp.route("/<id>", methods=["GET"])
def obtener_marca(id):
    try:
        marca = Marca.obtener_por_id(id)

        if marca:
            return jsonify(marca), 200

        return jsonify({"mensaje": "Marca no encontrada"}), 404

    except InvalidId:
        return jsonify({"mensaje": "ID de marca inválido"}), 400


# Crear una marca
@marcas_bp.route("/", methods=["POST"])
def crear_marca():
    datos = request.get_json()

    if not datos:
        return jsonify({"mensaje": "Debe enviar los datos de la marca"}), 400

    campos_requeridos = ["nombre", "pais_origen", "sitio_web"]

    for campo in campos_requeridos:
        if campo not in datos:
            return jsonify({
                "mensaje": f"El campo {campo} es obligatorio"
            }), 400

    nuevo_id = Marca.crear(datos)

    return jsonify({
        "mensaje": "Marca creada correctamente",
        "id": nuevo_id
    }), 201


# Actualizar una marca
@marcas_bp.route("/<id>", methods=["PUT"])
def actualizar_marca(id):
    try:
        datos = request.get_json()

        if not datos:
            return jsonify({"mensaje": "Debe enviar los datos a actualizar"}), 400

        marca = Marca.obtener_por_id(id)

        if not marca:
            return jsonify({"mensaje": "Marca no encontrada"}), 404

        Marca.actualizar(id, datos)

        return jsonify({
            "mensaje": "Marca actualizada correctamente"
        }), 200

    except InvalidId:
        return jsonify({"mensaje": "ID de marca inválido"}), 400


# Eliminar una marca
@marcas_bp.route("/<id>", methods=["DELETE"])
def eliminar_marca(id):
    try:
        marca = Marca.obtener_por_id(id)

        if not marca:
            return jsonify({"mensaje": "Marca no encontrada"}), 404

        Marca.eliminar(id)

        return jsonify({
            "mensaje": "Marca eliminada correctamente"
        }), 200

    except InvalidId:
        return jsonify({"mensaje": "ID de marca inválido"}), 400


