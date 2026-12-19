from werkzeug.security import check_password_hash, generate_password_hash

from database.db import get_connection


def autenticar_administrador(usuario, senha):
    """Valida as credenciais e retorna os dados básicos do administrador."""
    conexao = get_connection()
    cursor = None

    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT id, usuario, senha_hash
            FROM administradores
            WHERE usuario = %s
            """,
            (usuario,)
        )

        administrador = cursor.fetchone()

        if not administrador:
            return None

        if not check_password_hash(administrador["senha_hash"], senha):
            return None

        return {
            "id": administrador["id"],
            "usuario": administrador["usuario"]
        }

    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()


def criar_administrador(usuario, senha):
    """Cria o primeiro administrador da instância, sem cadastro pela API."""
    conexao = get_connection()
    cursor = None

    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT COUNT(*) FROM administradores")

        if cursor.fetchone()[0] > 0:
            raise ValueError(
                "Já existe um administrador cadastrado nesta instância."
            )

        senha_hash = generate_password_hash(senha)

        cursor.execute(
            """
            INSERT INTO administradores (usuario, senha_hash)
            VALUES (%s, %s)
            """,
            (usuario, senha_hash)
        )

        conexao.commit()

    except Exception:
        conexao.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()
