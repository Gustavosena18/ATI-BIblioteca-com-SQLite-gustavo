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

def atualização_disponibilidade(id_livro):
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()
        cursor.execute("SELECT disponivel FROM livros WHERE id = ?", (id_livro,))
        resultado = cursor.fetchone() 
        if resultado [0] == "Sim":
            novo_status = "Não"
        else:
            novo_status = "Sim"
        cursor.execute("UPDATE livros SET disponivel = ? WHERE id = ?", (novo_status, id_livro))
        conexao.commit()
    except Exception as erro:
        print(f"Ocorreu um erro {erro}")
    finally:
        #Sempre fechar a conexão
        if conexao:
            conexao.close()

livro_id = input("Digite o Id do livro que voce degeja atualização: ")
atualização_disponibilidade(livro_id)


def remover_livros(id_livros):
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()

        cursor.execute("DELETE FROM livros WHERE id = ?", (id_livros,))
        #Confirmando as alterações no banco
        conexao.commit()
        # Verificando se algum aluno foi realmente deletado
        if cursor.rowcount > 0:
            print("livro foi removido com sucesso")
        else:
            print("Nenhum livro encontrado com o ID fornecido.")
    except Exception as erro:
        #Caso ocorra algum erro no banco
        print(f"erro ao tentar excluir aluno {erro}")
    finally:
        #Sempre fechar a conexão
        if conexao:
            conexao.close()

deletar = int(input("Digite o id de livro que deseja deletar: "))
remover_livros(deletar)

cadastro = {}

while True:
    print("\n1 - Cadastrar")
    print("2 - Listar")
    print("3 - Atualizar")
    print("4 - Remover")
    print("5 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # Coletar dados com input e salvar no dicionário
        ...
    elif opcao == "2":
        # Listar todos usando .items()
        ...
    elif opcao == "3":
        # Atualizar dados do personagem
        ...
    elif opcao == "4":
        # Remover com del
        ...
    elif opcao == "5":
        print("Saindo do sistema.")
        break
    else:
        print("Opção inválida.")
