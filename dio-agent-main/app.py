import sqlite3

def login(usuario, senha):
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()
    query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()
    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."