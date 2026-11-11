
from flask import Blueprint, request, jsonify
from app.models.usuarios import Usuario
from app import mongo
from bson.errors import InvalidId
from datetime import datetime, timedelta
import secrets


usuarios_bp = Blueprint("usuarios", __name__)


# Inicio de sesión
@usuarios_bp.route("/login", methods=["POST"])
def iniciar_sesion():

    datos = request.get_json()

    if not datos:
        return jsonify({"error": "datos requeridos"}), 400

    username = datos.get("username")
    password = datos.get("password")

    if not username or not password:
        return jsonify({"error": "username y password requeridos"}), 400

    usuario = Usuario.autenticar(username, password)

    if not usuario:
        return jsonify({"error": "credenciales incorrectas"}), 401

    token = secrets.token_hex(32)

    expiracion = datetime.utcnow() + timedelta(hours=24)

    mongo.db.tokens.insert_one({
        "token": token,
        "expiracion": expiracion,
        "usuario_id": usuario["id"],
        "rol": usuario["rol"]
    })

    return jsonify({
        "mensaje": "inicio de sesion exitoso",
        "token": token,
        "usuario": usuario["username"],
        "rol": usuario["rol"]
    }), 200


# Consultar todos los usuarios
@usuarios_bp.route("/", methods=["GET"])
def obtener_usuarios():

    usuarios = Usuario.obtener_todos()

    return jsonify(usuarios), 200


# Consultar usuario por ID
@usuarios_bp.route("/<id>", methods=["GET"])
def obtener_usuario(id):

    try:
        usuario = Usuario.obtener_por_id(id)

        if usuario:
            return jsonify(usuario), 200

        return jsonify({"mensaje": "Usuario no encontrado"}), 404

    except InvalidId:
        return jsonify({"mensaje": "ID de usuario inválido"}), 400


# Crear usuario
@usuarios_bp.route("/", methods=["POST"])
def crear_usuario():

    datos = request.get_json()

    if not datos:
        return jsonify({"mensaje": "Debe enviar los datos del usuario"}), 400

    campos_requeridos = ["username", "email", "password", "rol"]

    for campo in campos_requeridos:
        if not datos.get(campo):
            return jsonify({"mensaje": f"El campo {campo} es obligatorio"}), 400

    nuevo_id = Usuario.crear(datos)

    return jsonify({
        "mensaje": "Usuario creado correctamente",
        "id": nuevo_id
    }), 201


# Actualizar usuario
@usuarios_bp.route("/<id>", methods=["PUT"])
def actualizar_usuario(id):

    try:
        datos = request.get_json()

        if not datos:
            return jsonify({"mensaje": "Debe enviar los datos a actualizar"}), 400

        usuario = Usuario.obtener_por_id(id)

        if not usuario:
            return jsonify({"mensaje": "Usuario no encontrado"}), 404

        Usuario.actualizar(id, datos)

        return jsonify({"mensaje": "Usuario actualizado correctamente"}), 200

    except InvalidId:
        return jsonify({"mensaje": "ID de usuario inválido"}), 400


# Eliminar usuario
@usuarios_bp.route("/<id>", methods=["DELETE"])
def eliminar_usuario(id):

    try:
        usuario = Usuario.obtener_por_id(id)

        if not usuario:
            return jsonify({"mensaje": "Usuario no encontrado"}), 404

        Usuario.eliminar(id)

        return jsonify({"mensaje": "Usuario eliminado correctamente"}), 200

    except InvalidId:
        return jsonify({"mensaje": "ID de usuario inválido"}), 400

