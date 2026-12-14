import sqlite3
from db.queries import CREATE_QUESTIONS_TABLE, CREATE_RESULTS_TABLE, CREATE_USERS_TABLE
from src.questions import QUESTIONS
from db.queries import GET_ALL_QUESTIONS, INSERT_QUESTION

from config import DATABASE


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    conn.execute(CREATE_USERS_TABLE)
    conn.execute(CREATE_QUESTIONS_TABLE)
    conn.execute(CREATE_RESULTS_TABLE)
    # Переносим результаты из ранней версии схемы, где таблица называлась result.
    legacy_table = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'result'"
    ).fetchone()
    if legacy_table:
        conn.execute(
            "INSERT OR IGNORE INTO results (id, user_id, question_id, is_correct) "
            "SELECT id, user_id, question_id, is_correct FROM result"
        )
    if not conn.execute(GET_ALL_QUESTIONS).fetchall():
        for q_text, q_answer in QUESTIONS:
            conn.execute(INSERT_QUESTION, (q_text, q_answer))
    conn.commit()
    conn.close()
