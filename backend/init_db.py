from pathlib import Path

from database.db import get_connection


def inicializar_banco():
    # Lê o script SQL com a estrutura inicial do banco
    caminho_schema = Path(__file__).resolve().parent / "database" / "schema.sql"
    script = caminho_schema.read_text(encoding="utf-8")

    conexao = None
    cursor = None

    try:
        conexao = get_connection()
        cursor = conexao.cursor()

        # Executa cada comando separadamente
        comandos = [comando.strip() for comando in script.split(";") if comando.strip()]

        for comando in comandos:
            cursor.execute(comando)

        print("Estrutura do banco de dados criada/verificada com sucesso.")

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()


if __name__ == "__main__":
    inicializar_banco()
