import sqlite3
from datetime import datetime

conn = sqlite3.connect("finance.db")
cursor = conn.cursor()

def create_tables():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        amount INTEGER,
        type TEXT,
        category TEXT,
        date TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS budget (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        limit_amount INTEGER
    )
    """)
    conn.commit()


def add_transaction(user_id, amount, t_type, category):
    cursor.execute("""
    INSERT INTO transactions (user_id, amount, type, category, date)
    VALUES (?, ?, ?, ?, ?)
    """, (user_id, amount, t_type, category, datetime.now()))
    conn.commit()


def get_stats(user_id):
    cursor.execute("SELECT SUM(amount) FROM transactions WHERE user_id=? AND type='income'", (user_id,))
    income = cursor.fetchone()[0] or 0

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE user_id=? AND type='expense'", (user_id,))
    expense = cursor.fetchone()[0] or 0

    return income, expense


def set_budget(user_id, amount):
    cursor.execute("DELETE FROM budget WHERE user_id=?", (user_id,))
    cursor.execute("INSERT INTO budget (user_id, limit_amount) VALUES (?, ?)", (user_id, amount))
    conn.commit()


def get_budget(user_id):
    cursor.execute("SELECT limit_amount FROM budget WHERE user_id=?", (user_id,))
    res = cursor.fetchone()
    return res[0] if res else None


def get_period_stats(user_id, days):
    cursor.execute(f"""
    SELECT type, SUM(amount) FROM transactions
    WHERE user_id=? AND date >= datetime('now', '-{days} day')
    GROUP BY type
    """, (user_id,))

    data = cursor.fetchall()

    income = 0
    expense = 0

    for t, amount in data:
        if t == "income":
            income = amount
        else:
            expense = amount

    return income, expense


def top_category(user_id):
    cursor.execute("""
    SELECT category, SUM(amount) as total FROM transactions
    WHERE user_id=? AND type='expense'
    GROUP BY category
    ORDER BY total DESC LIMIT 1
    """, (user_id,))

    return cursor.fetchone()


def clear_all_data(user_id):
    cursor.execute("""
    DELETE FROM transactions 
    WHERE user_id=?
    """, (user_id,))

    cursor.execute("""
    DELETE FROM budget 
    WHERE user_id=?
    """, (user_id,))

    conn.commit()