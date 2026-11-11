
from flask import Blueprint, request, jsonify
from app.models.prendas import Prenda
from bson.errors import InvalidId

prendas_bp = Blueprint("prendas", __name__)


# Consultar todas las prendas
@prendas_bp.route("/", methods=["GET"])
def obtener_prendas():
    prendas = Prenda.obtener_todas()
    return jsonify(prendas), 200


# Consultar una prenda por ID
@prendas_bp.route("/<id>", methods=["GET"])
def obtener_prenda(id):
    try:
        prenda = Prenda.obtener_por_id(id)

        if prenda:
            return jsonify(prenda), 200

        return jsonify({"mensaje": "Prenda no encontrada"}), 404

    except InvalidId:
        return jsonify({"mensaje": "ID de prenda inválido"}), 400


# Crear una prenda
@prendas_bp.route("/", methods=["POST"])
def crear_prenda():
    datos = request.get_json()

    if not datos:
        return jsonify({"mensaje": "Debe enviar los datos de la prenda"}), 400

    campos_requeridos = [
        "nombre",
        "marca",
        "talla",
        "precio",
        "cantidad_stock"
    ]

    for campo in campos_requeridos:
        if campo not in datos:
            return jsonify({
                "mensaje": f"El campo {campo} es obligatorio"
            }), 400

    nuevo_id = Prenda.crear(datos)

    return jsonify({
        "mensaje": "Prenda creada correctamente",
        "id": nuevo_id
    }), 201


# Actualizar una prenda
@prendas_bp.route("/<id>", methods=["PUT"])
def actualizar_prenda(id):
    try:
        datos = request.get_json()

        if not datos:
            return jsonify({"mensaje": "Debe enviar los datos a actualizar"}), 400

        prenda = Prenda.obtener_por_id(id)

        if not prenda:
            return jsonify({"mensaje": "Prenda no encontrada"}), 404

        Prenda.actualizar(id, datos)

        return jsonify({
            "mensaje": "Prenda actualizada correctamente"
        }), 200

    except InvalidId:
        return jsonify({"mensaje": "ID de prenda inválido"}), 400


# Eliminar una prenda
@prendas_bp.route("/<id>", methods=["DELETE"])
def eliminar_prenda(id):
    try:
        prenda = Prenda.obtener_por_id(id)

        if not prenda:
            return jsonify({"mensaje": "Prenda no encontrada"}), 404

        Prenda.eliminar(id)

        return jsonify({
            "mensaje": "Prenda eliminada correctamente"
        }), 200

    except InvalidId:
        return jsonify({"mensaje": "ID de prenda inválido"}), 400

