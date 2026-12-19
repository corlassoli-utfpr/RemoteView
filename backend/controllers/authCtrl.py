from functools import wraps

from flask import Blueprint, jsonify, request, session

from services.authService import autenticar_administrador


auth_bp = Blueprint("auth", __name__, url_prefix="/api/admin")


def administrador_necessario(funcao):
    """Restringe uma rota aos administradores autenticados."""
    @wraps(funcao)
    def verificar_autenticacao(*args, **kwargs):
        if "administrador_id" not in session:
            return jsonify({"erro": "Autenticação necessária."}), 401

        return funcao(*args, **kwargs)

    return verificar_autenticacao


@auth_bp.route("/login", methods=["POST"])
def login():
    dados = request.get_json(silent=True) or {}
    usuario = dados.get("usuario", "").strip()
    senha = dados.get("senha", "")

    if not usuario or not senha:
        return jsonify({"erro": "Informe usuário e senha."}), 400

    administrador = autenticar_administrador(usuario, senha)

    if administrador is None:
        return jsonify({"erro": "Usuário ou senha inválidos."}), 401

    session.clear()
    session.permanent = True
    session["administrador_id"] = administrador["id"]
    session["administrador_usuario"] = administrador["usuario"]

    return jsonify({
        "mensagem": "Autenticação realizada com sucesso.",
        "administrador": {"usuario": administrador["usuario"]}
    })


@auth_bp.route("/logout", methods=["POST"])
@administrador_necessario
def logout():
    session.clear()
    return jsonify({"mensagem": "Sessão encerrada."})


@auth_bp.route("/status", methods=["GET"])
def status():
    if "administrador_id" not in session:
        return jsonify({"autenticado": False})

    return jsonify({
        "autenticado": True,
        "administrador": {
            "usuario": session.get("administrador_usuario")
        }
    })
