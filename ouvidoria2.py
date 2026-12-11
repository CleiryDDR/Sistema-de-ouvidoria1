import mysql.connector


conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Cleiry@123",
    port=3306,
    database="sistema_ouvidoria"
)

cursor = conexao.cursor()

reclamacoes = []

cursor.execute("SELECT id, descricao FROM reclamacoes")
dados = cursor.fetchall()

for item in dados:
    reclamacao = {
        "id": item[0],
        "descricao": item[1]
    }
    reclamacoes.append(reclamacao)

opcao = "0"

while opcao != "7":

    print("--- Sistema de Ouvidoria ---")
    print("1 - Listar reclamações")
    print("2 - Adicionar reclamação")
    print("3 - Pesquisar reclamação")
    print("4 - Remover reclamação")
    print("5 - Quantidade de reclamações")
    print("6 - Substituir reclamação")
    print("7 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        if len(reclamacoes) == 0:
            print("Nenhuma reclamação cadastrada.")
        else:
            for i in range(len(reclamacoes)):
                print(i + 1, "-", reclamacoes[i]["descricao"])

    elif opcao == "2":
        descricao = input("Digite sua reclamação: ")

        cursor.execute(
            "INSERT INTO reclamacoes (descricao) VALUES (%s)",
            (descricao,)
        )
        conexao.commit()

        id_reclamacao = cursor.lastrowid

        reclamacao = {
            "id": id_reclamacao,
            "descricao": descricao
        }

        reclamacoes.append(reclamacao)

        print("Reclamação adicionada!")

    elif opcao == "3":
        pesquisa = input("Digite uma palavra: ").lower()
        encontrou = False

        for i in range(len(reclamacoes)):
            if pesquisa in reclamacoes[i]["descricao"].lower():
                print(i + 1, "-", reclamacoes[i]["descricao"])
                encontrou = True

        if encontrou == False:
            print("Nenhuma reclamação encontrada.")

    elif opcao == "4" or opcao == "6":
        if len(reclamacoes) == 0:
            print("Nenhuma reclamação cadastrada.")
        else:
            for i in range(len(reclamacoes)):
                print(i + 1, "-", reclamacoes[i]["descricao"])

            numero = int(input("Digite o número da reclamação: "))

            if numero >= 1 and numero <= len(reclamacoes):

                id_reclamacao = reclamacoes[numero - 1]["id"]

                if opcao == "4":
                    cursor.execute(
                        "DELETE FROM reclamacoes WHERE id = %s",
                        (id_reclamacao,)
                    )
                    conexao.commit()

                    reclamacoes.pop(numero - 1)

                    print("Reclamação removida!")

                else:
                    nova_reclamacao = input("Digite a nova reclamação: ")

                    cursor.execute(
                        "UPDATE reclamacoes SET descricao = %s WHERE id = %s",
                        (nova_reclamacao, id_reclamacao)
                    )
                    conexao.commit()

                    reclamacoes[numero - 1]["descricao"] = nova_reclamacao

                    print("Reclamação substituída!")

            else:
                print("Número inválido!")

    elif opcao == "5":
        cursor.execute("SELECT COUNT(*) FROM reclamacoes")
        total = cursor.fetchone()[0]

        print("Total de reclamações:", total)

    elif opcao == "7":
        print("Obrigado por utilizar nosso Sistema de Ouvidoria!")

    else:
        print("Opção inválida!")

cursor.close()
conexao.close()
