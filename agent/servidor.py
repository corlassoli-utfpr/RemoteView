import threading

from werkzeug.serving import make_server

from agent.app import app


class ServidorSala:
    """Executa o serviço HTTP da sala em uma thread separada."""

    def __init__(self, host="0.0.0.0", porta=5000):
        self.host = host
        self.porta = porta
        self._servidor = None
        self._thread = None

    def iniciar(self):
        if self._servidor is not None:
            return

        try:
            self._servidor = make_server(
                self.host,
                self.porta,
                app,
                threaded=True
            )
        except OSError as erro:
            raise RuntimeError(
                f"Não foi possível iniciar o serviço na porta {self.porta}: {erro}"
            ) from erro

        self._thread = threading.Thread(
            target=self._servidor.serve_forever,
            daemon=True
        )
        self._thread.start()

    def encerrar(self):
        if self._servidor is None:
            return

        self._servidor.shutdown()
        self._servidor.server_close()

        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=3)

        self._servidor = None
        self._thread = None
