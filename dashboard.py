import sqlite3
import pandas as pd

DATABASE_NAME = "security_tests.db"


def get_test_results():
    connection = sqlite3.connect(DATABASE_NAME)

    query = """
        SELECT
            id,
            test_prompt,
            attack_category,
            input_result,
            output_result,
            final_result,
            explanation
        FROM security_tests
        ORDER BY id DESC
    """

    data = pd.read_sql_query(query, connection)

    connection.close()

    return data