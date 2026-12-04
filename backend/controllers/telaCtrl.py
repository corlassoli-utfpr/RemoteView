from flask import Blueprint, Response, jsonify
from models import captura

tela_bp = Blueprint("tela", __name__)


@tela_bp.route("/api/monitores")
def listar_monitores():
    # Solicita ao Model a lista de monitores
    monitores = captura.listar_monitores()

    resposta = jsonify(monitores)
    resposta.headers["Access-Control-Allow-Origin"] = "*"

    return resposta


@tela_bp.route("/api/tela", defaults={"monitor_id": 1})
@tela_bp.route("/api/tela/<int:monitor_id>")
def compartilhar_tela(monitor_id):
    # Solicita a captura do monitor selecionado
    try:
        imagem = captura.capturar_tela(monitor_id)
    except ValueError:
        return jsonify({"erro": "Monitor inválido."}), 404

    # Retorna a imagem para quem está conectado
    resposta = Response(
        imagem,
        mimetype="image/jpeg"
    )

    resposta.headers["Cache-Control"] = "no-store"

    return resposta
