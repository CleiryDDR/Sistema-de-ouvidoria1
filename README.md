# Sistema de Ouvidoria

## Sobre o projeto

O Sistema de Ouvidoria foi desenvolvido em Python e integrado ao MySQL. A ideia é permitir o cadastro e o gerenciamento de reclamações por meio de um menu simples e interativo.

O projeto foi desenvolvido como atividade acadêmica, colocando em prática os conhecimentos de programação e banco de dados.

## Funcionalidades

O sistema permite:

- Listar reclamações cadastradas;
- Adicionar novas reclamações;
- Pesquisar reclamações por palavras;
- Remover reclamações;
- Substituir reclamações existentes;
- Consultar a quantidade total de registros;
- Encerrar o programa.

## Tecnologias utilizadas

- Python
- MySQL
- MySQL Connector
- PyCharm
- MySQL Workbench

## Banco de dados

Foi criado o banco de dados `sistema_ouvidoria`, com a tabela `reclamacoes`, composta por três campos:

- `id`: identifica cada reclamação;
- `descricao`: armazena o texto informado;
- `data_cadastro`: registra a data e a hora do cadastro.

## Como executar

1. Ter o Python e o MySQL instalados.
2. Criar o banco de dados e a tabela no MySQL Workbench.
3. Instalar o conector pelo terminal:

   ```bash
   pip install mysql-connector-python
   ```

4. Configurar os dados de acesso ao banco no código.
5. Executar o arquivo `ouvidoria2.py` pelo PyCharm.

## Considerações finais

O desenvolvimento do sistema permitiu trabalhar na prática com Python e MySQL, principalmente na utilização de listas, estruturas condicionais, repetições e comandos SQL. Também foi possível entender como armazenar e manipular informações em um banco de dados.
