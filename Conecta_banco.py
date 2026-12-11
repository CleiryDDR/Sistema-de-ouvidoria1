import mysql.connector

def conectar(host:str, user:str, password:str,port: int, database:str):

    try:

        conexao = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            port=port,
            database=database
        )

        #print("Conectado ao banco de dados")
    except mysql.connector.Error as erro:
        print(erro)


#conectar_banco("localhost","root","Cleiry@123",3306,"sistema_ouvidoria")