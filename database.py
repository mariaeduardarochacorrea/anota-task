# init database.py
import sqlite3 
from datetime import datetime

db = 'projeto.db'


def create_db():
    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    with open("schema.sql", "r", encoding="utf-8") as arq:
        script = arq.read()

       # executando o script para criar a tabela
    cursor.executescript(script)
    conn.commit()
    conn.close()
    print("Banco de dados (db) criado com sucesso!!")

# abrir conexao
def get_conn_db():
    return sqlite3.connect('projeto.db')

# ----------------------------------------------------------
def insert_task(titulo, desc, prioridade):
    with get_conn_db() as conn:
        cursor = conn.cursor()
        script_insert = "INSERT INTO tarefas(titulo, descricao, prioridade, status) VALUES(?,?,?, 'Pendente')"
        
        cursor.execute(script_insert, (titulo, desc, prioridade))
        conn.commit()

def select():
    with get_conn_db() as conn:
        cursor = conn.cursor()
        script_select = """
            SELECT
            titulo,
            descricao,
            prioridade,
            status
            
            FROM tarefas
        """
        
        cursor.execute(script_select)
        return cursor.fetchall()
    
from datetime import datetime

def update(id, nv_status):
    with get_conn_db() as conn:
        cursor = conn.cursor()

        if nv_status == "Concluída":
            sql_done = """
                UPDATE tarefas
                SET status = ?, data_conclusao = ?
                WHERE id = ?
            """
            cursor.execute(sql_done, (nv_status, datetime.now(), id))
        else:
            sql_done = """
                UPDATE tarefas
                SET status = ?, data_conclusao = ?
                WHERE id = ?
            """
            cursor.execute(sql_done, (nv_status, id))

        conn.commit()


def delete(id):
    with get_conn_db() as conn:
        cursor = conn.cursor()
        script_delete = """
            DELETE FROM tarefas
            WHERE ID = ?
        """
        cursor.execute(script_delete, (id,))

        
        conn.commit()


def dash_pendentes_concluidas():

    with get_conn_db() as conn:
        cursor = conn.cursor()
        script_dash = """
            SELECT status, COUNT(*)
            FROM tarefas
            GROUP BY status
        """

        cursor.execute(script_dash)
        r = cursor.fetchall()
        return r



if __name__ == "__main__":
    create_db()