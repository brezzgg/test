from classes import Task, UsersTable, Database

db = Database()  # database connection init
users_table = UsersTable(db)  # table init

def init_db():
    try:
        with db.cursor() as cursor:
            cursor.execute(
                """CREATE TABLE IF NOT EXISTS users (
                    id serial PRIMARY KEY,
                    title TEXT,        
                    description TEXT,                        
                    status TEXT,                       
                    priority INTEGER NOT NULL);"""
            )
            db.commit()
            print("[init_db] Table 'users' succesfully created!")
    except Exception as _ex:
        print(f"[ERROR] Table can't be created: {_ex}")

# testing add task function 
def test_1():
    try:
        test_task = Task("Buy milk", "V magnite u doma shojuna", "active", 1)
        users_table.add_task(test_task)
        print(f"[200] New task added in table!")

    except Exception as _ex:
        print(f"[ERROR] Error in adding new task in db: {_ex}")

# testing get task by id function
def test_2():
    try:
        users_table.get_task_by_id(1)

    except Exception as _ex:
        print(f"[ERROR] Error in getting task by id: {_ex}")

# testing get all tasks function
def test_3():
    try:
        users_table.get_tasks()

    except Exception as _ex:
        print(f"[ERROR] Error in getting all tasks: {_ex}")

# testing delete task by id function
def test_4():
    try:
        users_table.delete_task(2)

    except Exception as _ex:
        print(f"[ERROR] Error in deleting task by id: {_ex}")

# testing update task by id function
def test_5():
    try:
        users_table.update_task(1, "completed")

    except Exception as _ex:
        print(f"[ERROR] Error in updating task by id: {_ex}")

def main():
    # task_1 = Task("test", "testestetsetsetsetsetset", "active", 1)
    # init_db()
    # task_1.print_task()
    # task_1.change_status("compleated")
    # task_1.print_task()
    test_5()
    test_2()

if __name__ == '__main__':
    main()