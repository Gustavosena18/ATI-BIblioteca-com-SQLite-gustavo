import sqlite3


def criar_tabela():
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            ano INTEGER,
            disponivel TEXT
        )
        """)
    except Exception as erro:
        print(f"erro ao tentar criar a tabela {erro}")
    finally:
        #Sempre fechar a conexão
        if conexao:
            conexao.close()

def criar_livro(titulo, autor, ano):
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()
        cursor.execute("""
        INSERT INTO livros
        (titulo, autor, ano, disponivel)
        VALUES (? ,?,?,?)       
        """,
        (titulo, autor, ano, "sim"))
    except Exception as erro:
        print(f"erro ao tentar criar a tabela {erro}")
    finally:
        #Sempre fechar a conexão
        if conexao:
            conexao.close()
