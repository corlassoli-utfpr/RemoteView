from agent import app


if __name__ == "__main__":
    # Inicia o servidor para permitir conexões pela rede
    app.run(
        host="0.0.0.0",
        port=5000,
        threaded=True
    )
