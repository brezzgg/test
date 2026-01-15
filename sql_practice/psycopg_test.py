import psycopg2
from config import host, user, password, dbname, port


try:
    # connect to db
    conn = psycopg2.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=dbname
    )

    # the cursor for the perfoming database operations 
    # cursor = conn.cursor()

    # also we can do this with context manager
    with conn.cursor() as cursor:
        cursor.execute("SELECT version();")
        print(f"Server version: {cursor.fetchone()}")

    # -- CRUD-functions-- 

    # 1. create a new table 
    # with conn.cursor() as cursor:
    #     cursor.execute(
    #         """CREATE TABLE users(
    #             id serial PRIMARY KEY,
    #             first_name varchar(50) NOT NULL,
    #             nick_name varchar(50) NOT NULL);"""
    #     )
    #     conn.commit()
    #     print("[INFO] Table created succesfully")

    # 2. insert data into a table
    # with conn.cursor() as cursor:
    #     cursor.execute(
    #         """INSERT INTO users (first_name, nick_name) VALUES
    #         ('Pasha', 'Slon');"""
    #     )
    #     conn.commit()
    #     print("[INFO] Data was succesfully inserted")

    # 3. get data from table
    # with conn.cursor() as cursor:
    #     cursor.execute(
    #         """SELECT nick_name FROM users WHERE first_name = 'Pasha';"""
    #     )
    #     print(cursor.fetchone())
    
    # 4. delete a table
    # with conn.cursor() as cursor:
    #     cursor.execute(
    #         """DROP TABLE users;"""
    #     )
    #     conn.commit()
    #     print("[INFO] Table 'users' was deleted")
    
except Exception as _ex:
    print("[INFO] Error while working woth PosgreSQL", _ex)
finally:
    if conn:
        # cursor.close()
        conn.close()
        print("[INFO] PostgreSQL connection closed")

