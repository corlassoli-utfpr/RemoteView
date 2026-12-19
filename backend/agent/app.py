import os
from datetime import timedelta

from flask import Flask

from controllers.authCtrl import auth_bp
from controllers.sessoesCtrl import sessoes_bp
from controllers.telaCtrl import tela_bp


app = Flask(__name__)

# A chave é obrigatória para assinar os cookies de sessão
secret_key = os.getenv("SECRET_KEY")

if not secret_key:
    raise RuntimeError("Configure SECRET_KEY no arquivo .env.")

app.config.update(
    SECRET_KEY=secret_key,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE", "false").lower() == "true",
    PERMANENT_SESSION_LIFETIME=timedelta(hours=8)
)

# Registra as rotas da aplicação
app.register_blueprint(auth_bp)
app.register_blueprint(sessoes_bp)
app.register_blueprint(tela_bp)
