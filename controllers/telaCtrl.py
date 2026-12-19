from flask import Blueprint, Response, jsonify, request

from agent.sala import gerenciador_sala
from models import captura

tela_bp = Blueprint("tela", __name__)


def obter_token():
    autorizacao = request.headers.get("Authorization", "")
    esquema, _, token = autorizacao.partition(" ")
    if esquema.lower() != "bearer":
        return None
    return token.strip()


@tela_bp.route("/api/monitores")
def listar_monitores():
    return jsonify(captura.listar_monitores())


@tela_bp.route("/api/tela", defaults={"monitor_id": None})
@tela_bp.route("/api/tela/<int:monitor_id>")
def compartilhar_tela(monitor_id):
    token = obter_token()

    if not gerenciador_sala.autorizado(token):
        return jsonify({"erro": "Acesso não autorizado."}), 401

    monitor_sala = gerenciador_sala.monitor_id
    if monitor_id is None:
        monitor_id = monitor_sala
    elif monitor_id != monitor_sala:
        return jsonify({"erro": "Este monitor não está sendo compartilhado."}), 403

    try:
        imagem = captura.capturar_tela(monitor_id)
    except ValueError:
        return jsonify({"erro": "Monitor inválido."}), 404

    resposta = Response(imagem, mimetype="image/jpeg")
    resposta.headers["Cache-Control"] = "no-store"
    return resposta
