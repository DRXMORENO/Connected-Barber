from model.database import create_connection


def delete(email):
    mycursor, mydb = create_connection()
    mycursor.execute("delete from tabela_usuarios where email=%s", (email,))
    mycursor.close()
    mydb.close()


def insert(val):
    """ val deve ser uma tupla contendo os seguintes elementos:
        string - nome do usuário.
        string - email do usuário.
        string - senha do usuário.
        datetime - data de nascimento do usuário.
        string - telefone do usuário.
        string - cep do usuário.
        string - nível do usuário.
    """
    mycursor, mydb = create_connection()
    sql = str("INSERT INTO tabela_usuarios(nome,email,senha,data_de_nascimen" +
              "to,telefone,cep,nivel) values (%s, %s,%s,%s,%s,%s,%s)")
    mycursor.execute(sql, val)
    mydb.commit()
    mycursor.close()
    mydb.close()


def select(email):
    mycursor, mydb = create_connection()
    mycursor.execute("SELECT * FROM tabela_usuarios where email=%s", (email,))
    resultados = mycursor.fetchall()
    mycursor.close()
    mydb.close()
    return resultados


def update(campos, valores, email):
    if len(valores) != len(campos):
        raise ValueError('dimensões diferentes entre campos e valores.')
    mycursor, mydb = create_connection()
    formatada = ""
    for indice in range(0, len(campos)):
        formatada += campos[indice] + " = " + valores[indice] + ", "
    formatada.removesuffix(", ")
    sql = "UPDATE tabela_usuarios SET {} where email= '{}'".format(
        formatada, email)
    mycursor.execute(sql)
    mydb.commit()
    mycursor.close()
    mydb.close()
