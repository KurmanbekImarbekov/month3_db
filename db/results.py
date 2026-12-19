from db.queries import (INSERT_RESULT, GET_SCORE_BY_USER_ID,
                        GET_HARDEST_QUESTION, GET_TOP_USERS)
from db.database import get_db


def save_result(user_id: int, question_id: int, is_correct: bool):
    conn = get_db()
    conn.execute(INSERT_RESULT, (user_id, question_id, int(is_correct)))
    conn.commit()
    conn.close()



def get_score(user_id):
    conn = get_db()
    row = conn.execute(GET_SCORE_BY_USER_ID, (user_id, )).fetchone()
    conn.close()
    return dict(row) if row else {'total': 0, 'correct': 0}


def get_hardest_question():
    conn = get_db()
    row = conn.execute(GET_HARDEST_QUESTION).fetchone()
    conn.close()
    return dict(row) if row else None


def get_top_users():
    conn = get_db()
    rows = conn.execute(GET_TOP_USERS).fetchall()
    conn.close()
    return [dict(row) for row in rows]
