import mysql.connector

from database.db import get_connection


conexao = None
cursor = None

try:
    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute("SELECT DATABASE(), VERSION()")
    resultado = cursor.fetchone()

    print("Conexão estabelecida com sucesso!")
    print(f"Banco de dados: {resultado[0]}")
    print(f"Versão do MySQL: {resultado[1]}")

except (mysql.connector.Error, ValueError) as erro:
    print(f"Erro ao conectar ao banco de dados: {erro}")

finally:
    if cursor is not None:
        cursor.close()

    if conexao is not None and conexao.is_connected():
        conexao.close()
