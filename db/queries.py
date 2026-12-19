# QUESTIONS
# RESULTS
# USERS


# USERS
# --- CREATE TABLES ---
CREATE_USERS_TABLE = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER NOT NULL UNIQUE,
        username TEXT
    )
"""


CREATE_QUESTIONS_TABLE = """
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question_text TEXT NOT NULL,
        correct_answer TEXT NOT NULL 
    )
"""

CREATE_RESULTS_TABLE = """
    CREATE TABLE IF NOT EXISTS results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        question_id INTEGER NOT NULL,
        is_correct BOOLEAN NOT NULL DEFAULT 0,

        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE
    )

"""


GET_USER_BY_TG_ID = "SELECT * FROM users WHERE telegram_id = ?"

INSERT_USER = "INSERT OR IGNORE INTO users (telegram_id, username) VALUES (?, ?)"

UPDATE_USER_USERNAME = "UPDATE users SET username = ? WHERE telegram_id = ?"

DELETE_USER = "DELETE FROM users WHERE telegram_id = ?"


GET_ALL_QUESTIONS = 'SELECT * FROM questions'

GET_QUESTION_BY_ID = 'SELECT * FROM questions WHERE id = ?'

INSERT_QUESTION = 'INSERT INTO questions (question_text, correct_answer) VALUES (?, ?)'


INSERT_RESULT = 'INSERT INTO results (user_id, question_id, is_correct) VALUES (?, ?, ?)'

GET_SCORE_BY_USER_ID = """
    SELECT COUNT(*) AS total,
            COALESCE(SUM(is_correct), 0) AS correct
            FROM results
            WHERE user_id = ?
"""


GET_HARDEST_QUESTION = """
    SELECT q.id, q.question_text, COUNT(r.id) AS attempts,
           COALESCE(SUM(r.is_correct), 0) AS correct
    FROM questions q
    LEFT JOIN results r ON r.question_id = q.id
    GROUP BY q.id
    HAVING COUNT(r.id) > 0
    ORDER BY (1.0 * COALESCE(SUM(r.is_correct), 0) / COUNT(r.id)) ASC,
             COUNT(r.id) DESC, q.id ASC
    LIMIT 1
"""

GET_TOP_USERS = """
    SELECT u.username, u.telegram_id,
           COALESCE(SUM(r.is_correct), 0) AS correct,
           COUNT(r.id) AS total
    FROM users u
    JOIN results r ON r.user_id = u.id
    GROUP BY u.id
    ORDER BY correct DESC, total DESC, u.id ASC
    LIMIT 3
"""

