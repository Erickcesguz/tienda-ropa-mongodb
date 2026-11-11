
from flask import Blueprint, request, jsonify
from app.models.ventas import Venta
from bson.errors import InvalidId

ventas_bp = Blueprint("ventas", __name__)


# Consultar todas las ventas
@ventas_bp.route("/", methods=["GET"])
def obtener_ventas():
    ventas = Venta.obtener_todas()
    return jsonify(ventas), 200


# Consultar una venta por ID
@ventas_bp.route("/<id>", methods=["GET"])
def obtener_venta(id):
    try:
        venta = Venta.obtener_por_id(id)

        if venta:
            return jsonify(venta), 200

        return jsonify({"mensaje": "Venta no encontrada"}), 404

    except InvalidId:
        return jsonify({"mensaje": "ID de venta inválido"}), 400


# Crear una venta
@ventas_bp.route("/", methods=["POST"])
def crear_venta():
    datos = request.get_json()

    if not datos:
        return jsonify({"mensaje": "Debe enviar los datos de la venta"}), 400

    campos_requeridos = [
        "prenda",
        "fecha_venta",
        "cantidad",
        "total",
        "usuario"
    ]

    for campo in campos_requeridos:
        if campo not in datos:
            return jsonify({
                "mensaje": f"El campo {campo} es obligatorio"
            }), 400

    if not isinstance(datos["prenda"], dict) or not datos["prenda"].get("nombre"):
        return jsonify({
            "mensaje": "Debe indicar el nombre de la prenda"
        }), 400

    if not isinstance(datos["usuario"], dict) or not datos["usuario"].get("username"):
        return jsonify({
            "mensaje": "Debe indicar el username del usuario"
        }), 400

    nuevo_id = Venta.crear(datos)

    return jsonify({
        "mensaje": "Venta creada correctamente",
        "id": nuevo_id
    }), 201


# Actualizar una venta
@ventas_bp.route("/<id>", methods=["PUT"])
def actualizar_venta(id):
    try:
        datos = request.get_json()

        if not datos:
            return jsonify({"mensaje": "Debe enviar los datos a actualizar"}), 400

        venta = Venta.obtener_por_id(id)

        if not venta:
            return jsonify({"mensaje": "Venta no encontrada"}), 404

        Venta.actualizar(id, datos)

        return jsonify({
            "mensaje": "Venta actualizada correctamente"
        }), 200

    except InvalidId:
        return jsonify({"mensaje": "ID de venta inválido"}), 400


# Eliminar una venta
@ventas_bp.route("/<id>", methods=["DELETE"])
def eliminar_venta(id):
    try:
        venta = Venta.obtener_por_id(id)

        if not venta:
            return jsonify({"mensaje": "Venta no encontrada"}), 404

        Venta.eliminar(id)

        return jsonify({
            "mensaje": "Venta eliminada correctamente"
        }), 200

    except InvalidId:
        return jsonify({"mensaje": "ID de venta inválido"}), 400

@ventas_bp.route("/reportes/marcas-con-ventas", methods=["GET"])
def reporte_marcas_con_ventas():
    resultado = Venta.marcas_con_ventas()
    return jsonify(resultado), 200

@ventas_bp.route("/reportes/prendas-vendidas-stock", methods=["GET"])
def reporte_prendas_vendidas_stock():
    resultado = Venta.prendas_vendidas_stock()
    return jsonify(resultado), 200

@ventas_bp.route("/reportes/top-5-marcas", methods=["GET"])
def reporte_top_5_marcas():
    resultado = Venta.top_5_marcas_mas_vendidas()
    return jsonify(resultado), 200