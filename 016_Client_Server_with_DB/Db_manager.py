import sqlite3

class Db_manager:
    def __init__(self):
        self.connection = sqlite3.connect("clients.db")
        self.cursor = self.connection.cursor()
        self.create_table("clients")

    def create_table(self, table_name):
        command = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            id INTEGER PRIMARY KEY,
            login_email TEXT NOT NULL,
            password TEXT NOT NULL
        )
        """
        self.cursor.execute(command)


    def insert_record( self, table_name, login_email, password):
        self.cursor.execute(
            f"INSERT INTO {table_name} ( login_email, password ) VALUES (?, ?)",
            ( login_email, password)
        )


    def get_all_records(self, table_name):
        self.cursor.execute(f"SELECT * FROM {table_name}")
        return self.cursor.fetchall()


    def commit_and_close(self):
        self.connection.commit()
        self.connection.close()

if __name__ == "__main__":
    db_mngr = Db_manager()
    db_mngr.create_table("clients")