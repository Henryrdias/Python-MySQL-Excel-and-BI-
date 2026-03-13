from database import get_connection, create_tables
from excel_service import read_excel
from config import EXCEL_FILES
from logger import log_info, log_error

def insert_clients(cursor, data):

    for _, row in data.iterrows():

        sql = """
        INSERT INTO clientes (nome, email, telefone)
        VALUES (%s,%s,%s)
        """

        values = (
            row["nome"],
            row["email"],
            row["telefone"]
        )

        cursor.execute(sql, values)


def insert_products(cursor, data):

    for _, row in data.iterrows():

        sql = """
        INSERT INTO produtos (nome_produto, preco, estoque)
        VALUES (%s,%s,%s)
        """

        values = (
            row["produto"],
            row["preco"],
            row["estoque"]
        )

        cursor.execute(sql, values)


def main():

    try:

        conn = get_connection()
        cursor = conn.cursor()

        create_tables(cursor)

        clientes = read_excel(EXCEL_FILES["clientes"])
        produtos = read_excel(EXCEL_FILES["produtos"])

        if clientes is not None:
            insert_clients(cursor, clientes)
            log_info("Clientes inseridos com sucesso")

        if produtos is not None:
            insert_products(cursor, produtos)
            log_info("Produtos inseridos com sucesso")

        conn.commit()

        cursor.close()
        conn.close()

        print("Automação finalizada!")

    except Exception as e:

        log_error(f"Erro na execução: {e}")
        print("Erro durante a execução.")


if __name__ == "__main__":
    main()