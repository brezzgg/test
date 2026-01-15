import psycopg2
from config import host, port, user, password, dbname

class Database:
    def __init__(self):
        self.connection = psycopg2.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=dbname
        )
    
    def cursor(self):
        return self.connection.cursor()

    def commit(self):
        return self.connection.commit()
    
    def close(self):
        return self.connection.close()

class Task:
    def __init__(self, title: str, description: str, status: str, priority: int):
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority

    def print_task(self) -> None:
        print(
            f"Title: {self.title}\n"
            f"Decription: {self.description}\n"
            f"Status: {self.status}\n"
            f"Priority: {self.priority}"
            )

    def change_status(self, new_status: str):
        old = self.status
        self.status = new_status
        print(f"[INFO] Status of task '{self.title}' succesfully changed! ({old} --> {self.status})")


class UsersTable:
    def __init__(self, db: Database):
        self.db = db

    def add_task(self, task: Task):
        with self.db.cursor() as cursor: 
            cursor.execute(
                """INSERT INTO users (title, description, status, priority)
                VALUES (%s, %s, %s, %s)""", (task.title, task.description, task.status, task.priority)
            )
            self.db.commit()
            print(f"[INFO] New task '{task.title}' succesfully added!")

    def get_task_by_id(self, id: int) -> None:
        with self.db.cursor() as cursor:
            cursor.execute(
                """SELECT * FROM users WHERE id = %s
                """, (id,))
            print(cursor.fetchone())
            
    def get_tasks(self) -> None:
        with self.db.cursor() as cursor:
            cursor.execute(
                """SELECT * FROM users"""
            )
            print(cursor.fetchall())

    def update_task(self, id: int, new_status: str):
        with self.db.cursor() as cursor:
            cursor.execute(
                """UPDATE users SET status = %s
                WHERE id = %s""", (new_status, id,)
            )
            self.db.commit()

    def delete_task(self, id: int):
        with self.db.cursor() as cursor:
            cursor.execute(
                """ DELETE FROM users
                WHERE id = %s""", (id,)
            )
            self.db.commit()

    def drop_table(self):
        with self.db.cursor() as cursor:
            cursor.execute(
                """DROP TABLE users"""
            )
            self.db.commit()





    


        

