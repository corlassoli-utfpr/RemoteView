import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv


# Localiza o arquivo .env na raiz do projeto
ROOT_DIR = Path(__file__).resolve().parents[2]
load_dotenv(ROOT_DIR / ".env")


def get_connection():
    # Obtém as configurações do banco de dados
    configuracoes = {
        "host": os.getenv("DB_HOST", "127.0.0.1"),
        "port": int(os.getenv("DB_PORT", "3307")),
        "database": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD")
    }

    # Verifica se as configurações obrigatórias existem
    obrigatorias = ["database", "user", "password"]

    if any(not configuracoes[campo] for campo in obrigatorias):
        raise ValueError("Configurações do banco de dados incompletas.")

    return mysql.connector.connect(**configuracoes)
