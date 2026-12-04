import webbrowser
from agent import app


if __name__ == "__main__":
    # Abre a interface no navegador
    webbrowser.open("http://127.0.0.1:5000")

    # Inicia o servidor para permitir conexões pela rede
    app.run(
        host="0.0.0.0",
        port=5000,
        threaded=True
    )
