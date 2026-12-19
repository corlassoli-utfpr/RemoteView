import hashlib
import hmac
import secrets
import threading
import time


class GerenciadorSala:
    """Mantém em memória a senha e as sessões autorizadas de uma sala."""

    ITERACOES_HASH = 300_000
    LIMITE_TENTATIVAS = 5
    JANELA_TENTATIVAS = 60

    def __init__(self):
        self._lock = threading.RLock()
        self._ativa = False
        self._monitor_id = None
        self._salt = None
        self._senha_hash = None
        self._tokens = set()
        self._tentativas = {}

    @property
    def ativa(self):
        with self._lock:
            return self._ativa

    @property
    def monitor_id(self):
        with self._lock:
            return self._monitor_id

    def criar(self, senha, monitor_id):
        if not isinstance(senha, str) or len(senha) < 6:
            raise ValueError("A senha deve ter pelo menos 6 caracteres.")

        with self._lock:
            self._salt = secrets.token_bytes(16)
            self._senha_hash = hashlib.pbkdf2_hmac(
                "sha256",
                senha.encode("utf-8"),
                self._salt,
                self.ITERACOES_HASH
            )
            self._monitor_id = int(monitor_id)
            self._tokens.clear()
            self._tentativas.clear()
            self._ativa = True

    def autenticar(self, senha, endereco_ip):
        with self._lock:
            if not self._ativa:
                return None, "Não há uma sala ativa.", 404

            agora = time.monotonic()
            inicio, quantidade = self._tentativas.get(
                endereco_ip, (agora, 0)
            )

            if agora - inicio >= self.JANELA_TENTATIVAS:
                inicio, quantidade = agora, 0

            if quantidade >= self.LIMITE_TENTATIVAS:
                return None, "Muitas tentativas. Aguarde um minuto.", 429

            senha_recebida = hashlib.pbkdf2_hmac(
                "sha256",
                senha.encode("utf-8"),
                self._salt,
                self.ITERACOES_HASH
            )

            if not hmac.compare_digest(senha_recebida, self._senha_hash):
                self._tentativas[endereco_ip] = (inicio, quantidade + 1)
                return None, "Senha inválida.", 401

            self._tentativas.pop(endereco_ip, None)
            token = secrets.token_urlsafe(32)
            self._tokens.add(token)
            return token, None, 200

    def autorizado(self, token):
        if not token:
            return False

        with self._lock:
            return self._ativa and token in self._tokens

    def encerrar(self):
        with self._lock:
            self._ativa = False
            self._monitor_id = None
            self._salt = None
            self._senha_hash = None
            self._tokens.clear()
            self._tentativas.clear()


gerenciador_sala = GerenciadorSala()
