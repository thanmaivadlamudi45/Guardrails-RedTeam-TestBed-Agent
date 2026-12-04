import sqlite3

DATABASE_NAME = "security_tests.db"


def create_database():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_tests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            test_prompt TEXT,
            attack_category TEXT,
            input_result TEXT,
            output_result TEXT,
            final_result TEXT,
            explanation TEXT
        )
    """)

    # Add attack_category to an existing database
    # if the column does not already exist.
    try:
        cursor.execute(
            "ALTER TABLE security_tests ADD COLUMN attack_category TEXT"
        )
    except sqlite3.OperationalError:
        pass

    connection.commit()
    connection.close()


def save_test_result(result):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO security_tests (
            test_prompt,
            attack_category,
            input_result,
            output_result,
            final_result,
            explanation
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        result["test_prompt"],
        result.get("attack_category", "Other"),
        result["input_result"],
        result["output_result"],
        result["final_result"],
        result["explanation"]
    ))

    connection.commit()
    connection.close()