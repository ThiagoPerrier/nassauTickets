

import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Carregar as configurações do arquivo .env
load_dotenv()

def conectar():
    try:
        conexao = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        if conexao.is_connected():
            print("Conexão com o MySQL realizada com sucesso!")
            return conexao

    except Error as erro:
        print(f"Erro ao conectar ao MySQL: {erro}")
        return None
