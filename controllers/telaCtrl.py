from flask import Blueprint, Response
from models import captura

tela_bp = Blueprint("tela", __name__)


@tela_bp.route("/api/tela")
def compartilhar_tela():
    # Solicita a captura ao Model
    imagem = captura.capturar_tela()

    # Retorna a imagem para quem está conectado
    resposta = Response(
        imagem,
        mimetype="image/jpeg"
    )

    resposta.headers["Cache-Control"] = "no-store"

    return resposta
