from model.database import create_connection


def insert(descricao):
    cursor, banco = create_connection()
    cursor.execute("insert into tabela_portfolios(id ,descricao)" +
                   "values (default, {});".format(descricao))
    cursor.execute('SELECT MAX(id) FROM tabela_portfolios;')
    id_portfolio = cursor.fetchall()
    cursor.close()
    banco.close()
    return id_portfolio


def update(descricao, id_user):
    mycursor, mydb = create_connection()
    sql = "UPDATE tabela_portfolios SET descricao = %s WHERE id = %d"
    mycursor.execute(sql, (descricao, id_user))
    mydb.commit()
    mycursor.close()
    mydb.close()


def select(id_portfolio):
    mycursor, mydb = create_connection()
    # Conectando ao banco da barbearia OK
    results = None

    # Executando o SELECT
    query = "SELECT * FROM tabela_portfolios WHERE id = %d"
    cursor.execute(query, (id_portfolio,))

    results = cursor.fetchall()

    # Fechar conexão OK
    cursor.close()
    mydb.close()

    # Retornando os resultados da seleção
    return results


def delete(id_portfolio):

    # Configurações e conexão com o banco de dados da barbearia OK
    cursor, mydb = create_connection()

    # Executando a função de  DELETE
    query = "DELETE FROM tabela_portfolios WHERE id = %d"
    cursor.execute(query, (id_portfolio,))

    # Confirmando se o id foi deletado
    mydb.commit()

    # Fechando o cursor e a conexão com o banco da barbearia OK
    cursor.close()
    mydb.close()
