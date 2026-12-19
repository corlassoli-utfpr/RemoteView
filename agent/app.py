from flask import Flask, jsonify, render_template, request

from agent.sala import gerenciador_sala
from controllers.telaCtrl import tela_bp

app = Flask(
    __name__,
    template_folder="../views",
    static_folder="../views/static"
)

# Registra as rotas de compartilhamento de tela.
app.register_blueprint(tela_bp)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/sala/entrar", methods=["POST"])
def entrar_na_sala():
    dados = request.get_json(silent=True) or {}
    senha = dados.get("senha")

    if not isinstance(senha, str) or not senha:
        return jsonify({"erro": "Informe a senha da sala."}), 400

    token, erro, status = gerenciador_sala.autenticar(
        senha,
        request.remote_addr or "desconhecido"
    )

    if erro:
        return jsonify({"erro": erro}), status

    return jsonify({"token": token})


@app.errorhandler(404)
def rota_nao_encontrada(_erro):
    return jsonify({"erro": "Recurso não encontrado."}), 404
