import unittest

from agent.sala import GerenciadorSala


class TestGerenciadorSala(unittest.TestCase):
    def setUp(self):
        self.sala = GerenciadorSala()

    def test_cria_sala_com_senha_protegida(self):
        self.sala.criar("senha-segura", 1)

        self.assertTrue(self.sala.ativa)
        self.assertEqual(self.sala.monitor_id, 1)
        self.assertEqual(len(self.sala._senha_hash), 32)
        self.assertNotEqual(self.sala._salt, b"senha-segura")

    def test_autentica_senha_correta(self):
        self.sala.criar("senha-segura", 2)

        token, erro, status = self.sala.autenticar(
            "senha-segura", "192.168.0.10"
        )

        self.assertIsNone(erro)
        self.assertEqual(status, 200)
        self.assertTrue(self.sala.autorizado(token))

    def test_rejeita_senha_incorreta(self):
        self.sala.criar("senha-segura", 1)

        token, erro, status = self.sala.autenticar(
            "senha-errada", "192.168.0.10"
        )

        self.assertIsNone(token)
        self.assertEqual(status, 401)
        self.assertFalse(self.sala.autorizado(token))

    def test_limita_tentativas_de_senha(self):
        self.sala.criar("senha-segura", 1)

        for _ in range(self.sala.LIMITE_TENTATIVAS):
            self.sala.autenticar("incorreta", "192.168.0.10")

        token, erro, status = self.sala.autenticar(
            "senha-segura", "192.168.0.10"
        )

        self.assertIsNone(token)
        self.assertEqual(status, 429)

    def test_encerrar_invalida_sessoes(self):
        self.sala.criar("senha-segura", 1)
        token, _, _ = self.sala.autenticar(
            "senha-segura", "192.168.0.10"
        )

        self.sala.encerrar()

        self.assertFalse(self.sala.ativa)
        self.assertFalse(self.sala.autorizado(token))


if __name__ == "__main__":
    unittest.main()
