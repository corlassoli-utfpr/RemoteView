from flask import Blueprint, jsonify, request, session

from controllers.authCtrl import administrador_necessario
from services.sessaoService import (
    buscar_sessao,
    criar_sessao,
    encerrar_sessao,
    listar_sessoes,
)


sessoes_bp = Blueprint("sessoes", __name__, url_prefix="/api/sessoes")


@sessoes_bp.route("", methods=["POST"])
@administrador_necessario
def criar():
    dados = request.get_json(silent=True) or {}
    nome = dados.get("nome", "")

    if not isinstance(nome, str):
        return jsonify({"erro": "O nome da sessão deve ser um texto."}), 400

    nome = nome.strip()

    if not nome or len(nome) > 100:
        return jsonify({"erro": "O nome deve conter entre 1 e 100 caracteres."}), 400

    sessao = criar_sessao(session["administrador_id"], nome)

    return jsonify({
        "mensagem": "Sessão criada com sucesso.",
        "sessao": sessao
    }), 201


@sessoes_bp.route("", methods=["GET"])
@administrador_necessario
def listar():
    sessoes = listar_sessoes(session["administrador_id"])
    return jsonify({"sessoes": sessoes})


@sessoes_bp.route("/<int:sessao_id>", methods=["GET"])
@administrador_necessario
def consultar(sessao_id):
    sessao = buscar_sessao(session["administrador_id"], sessao_id)

    if sessao is None:
        return jsonify({"erro": "Sessão não encontrada."}), 404

    return jsonify({"sessao": sessao})


@sessoes_bp.route("/<int:sessao_id>/encerrar", methods=["PATCH"])
@administrador_necessario
def encerrar(sessao_id):
    sessao = encerrar_sessao(session["administrador_id"], sessao_id)

    if sessao is None:
        return jsonify({"erro": "Sessão não encontrada."}), 404

    return jsonify({
        "mensagem": "Sessão encerrada com sucesso.",
        "sessao": sessao
    })
