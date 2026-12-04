from flask import Flask, render_template, Response
import mss
from PIL import Image
from io import BytesIO

app = Flask(__name__, template_folder="../controller")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/tela")
def compartilhar_tela():
    # Captura a tela principal do computador
    with mss.mss() as captura:
        monitor = captura.monitors[1]
        imagem = captura.grab(monitor)

    # Converte a captura para uma imagem JPEG
    imagem_pil = Image.frombytes(
        "RGB",
        imagem.size,
        imagem.rgb
    )

    buffer = BytesIO()
    imagem_pil.save(buffer, format="JPEG", quality=70)
    buffer.seek(0)

    # Retorna a imagem para quem está conectado
    resposta = Response(
        buffer.getvalue(),
        mimetype="image/jpeg"
    )

    resposta.headers["Cache-Control"] = "no-store"

    return resposta
