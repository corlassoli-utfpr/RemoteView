from flask import Flask
from controllers.telaCtrl import tela_bp

app = Flask(
    __name__,
    template_folder="../views",
    static_folder="../views/static"
)

# Registra as rotas de compartilhamento de tela
app.register_blueprint(tela_bp)


@app.route("/")
def index():
    from flask import render_template
    return render_template("index.html")
