from flask import Flask
from controllers.telaCtrl import tela_bp

app = Flask(__name__)

# Registra as rotas de compartilhamento de tela
app.register_blueprint(tela_bp)
