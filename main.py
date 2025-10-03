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
        conexao.commit()
    except Exception as erro:
        print(f"erro ao tentar criar a tabela {erro}")
    finally:
        #Sempre fechar a conexão
        if conexao:
            conexao.close()
            
#criar_livro("Harry", "jk", 2000)

def Listagem_Livros():
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()
        cursor.execute("SELECT*FROM livros")
        for linha in cursor.fetchall():
            print(f"ID:{linha[0]}|TITULO:{linha[1]}|AUTOR:{2}|ANO:{3}")
        print("-"*50)
    except Exception as erro:
        print(f"erro ao tentar listar os livros {erro}")
    finally:
        #Sempre fechar a conexão
        if conexao:
            conexao.close()

Listagem_Livros()

def atualização_disponibilidade():
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()
        cursor.execute("SELECT disponivel FROM livros WHERE id = ?", (id_livro,))
        resultado = cursor.fetchone() 
        if resultado [0] == "Sim":
            novo_status = "Não"
        else:
            novo_status = "Sim"
        cursor.execute("UPDATE livros SET disponinel = ? WEERE id = ?", (novo_status, id_livro))
        conexao.commot()
    except Exception as erro:
        print(f"Ocorreu um erro {erro}")
    finally:
        #Sempre fechar a conexão
        if conexao:
            conexao.close()
    

