from database.db import get_connection


def _converter_sessao(sessao):
    """Converte os campos de data para texto antes de retornar a sessão."""
    if sessao is None:
        return None

    for campo in ("criada_em", "encerrada_em"):
        if sessao[campo] is not None:
            sessao[campo] = sessao[campo].isoformat()

    return sessao


def criar_sessao(administrador_id, nome):
    """Cria uma sessão vinculada ao administrador autenticado."""
    conexao = get_connection()
    cursor = None

    try:
        cursor = conexao.cursor()
        cursor.execute(
            """
            INSERT INTO sessoes (administrador_id, nome)
            VALUES (%s, %s)
            """,
            (administrador_id, nome)
        )
        sessao_id = cursor.lastrowid
        conexao.commit()

        return buscar_sessao(administrador_id, sessao_id)

    except Exception:
        conexao.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()


def listar_sessoes(administrador_id):
    """Lista somente as sessões pertencentes ao administrador."""
    conexao = get_connection()
    cursor = None

    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT id, nome, status, criada_em, encerrada_em
            FROM sessoes
            WHERE administrador_id = %s
            ORDER BY criada_em DESC, id DESC
            """,
            (administrador_id,)
        )

        return [_converter_sessao(sessao) for sessao in cursor.fetchall()]

    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()


def buscar_sessao(administrador_id, sessao_id):
    """Busca uma sessão sem permitir acesso às sessões de outro administrador."""
    conexao = get_connection()
    cursor = None

    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT id, nome, status, criada_em, encerrada_em
            FROM sessoes
            WHERE id = %s AND administrador_id = %s
            """,
            (sessao_id, administrador_id)
        )

        return _converter_sessao(cursor.fetchone())

    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()


def encerrar_sessao(administrador_id, sessao_id):
    """Encerra uma sessão pertencente ao administrador, sem alterar sessões alheias."""
    conexao = get_connection()
    cursor = None

    try:
        cursor = conexao.cursor()
        cursor.execute(
            """
            UPDATE sessoes
            SET status = 'encerrada', encerrada_em = CURRENT_TIMESTAMP
            WHERE id = %s
              AND administrador_id = %s
              AND status = 'ativa'
            """,
            (sessao_id, administrador_id)
        )
        conexao.commit()

    except Exception:
        conexao.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()

    return buscar_sessao(administrador_id, sessao_id)
