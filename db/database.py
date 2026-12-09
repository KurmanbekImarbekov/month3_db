import sqlite3
from db.queries import CREATE_QUWSTIONS_TABLE, CREATE_RESULT_TABLE, CREATE_USERS_TABLE


from config import DATABASE


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn 

def init_db():
    conn = get_db()
    conn.execute(CREATE_USERS_TABLE)
    conn.execute(CREATE_QUWSTIONS_TABLE)
    conn.execute(CREATE_RESULT_TABLE)
    conn.commit()
    conn.close()