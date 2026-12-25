
import sqlite3


# Database file location
DB_NAME = "database/history.db"


def create_table():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prompt_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            feature TEXT NOT NULL,
            input_text TEXT NOT NULL,
            output_text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()

    connection.close()


def save_history(feature, input_text, output_text):

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO prompt_history
        (feature, input_text, output_text)
        VALUES (?, ?, ?)
    """, (feature, input_text, output_text))

    connection.commit()

    connection.close()


def get_history():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, feature, input_text, output_text, created_at
        FROM prompt_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records


def search_history(search_text="", feature="All"):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    query = """
        SELECT id, feature, input_text, output_text, created_at
        FROM prompt_history
        WHERE 1=1
    """

    parameters = []

    # Search in input and output
    if search_text.strip():

        query += """
            AND (
                input_text LIKE ?
                OR output_text LIKE ?
            )
        """

        search_value = f"%{search_text.strip()}%"
        parameters.extend([search_value, search_value])

    # Filter by feature
    if feature != "All":

        query += " AND feature = ?"
        parameters.append(feature)

    query += " ORDER BY id DESC"

    cursor.execute(query, parameters)

    records = cursor.fetchall()

    connection.close()

    return records

    
def delete_history(record_id):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM prompt_history WHERE id = ?",
        (record_id,)
    )

    connection.commit()
    connection.close()