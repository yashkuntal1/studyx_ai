import sqlite3

def create_notification_table():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notifications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        message TEXT,
        status TEXT DEFAULT 'Unread',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def create_revision_table():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS revision_tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        subject TEXT,
        priority TEXT,
        status TEXT DEFAULT 'Pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def create_learning_analysis_table():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS learning_analysis (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        subject TEXT,
        total_attempted INTEGER DEFAULT 0,
        correct_answers INTEGER DEFAULT 0,
        accuracy REAL DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()

def add_freeze_column():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
        ALTER TABLE streaks
        ADD COLUMN freeze_count INTEGER DEFAULT 1
        """)
    except sqlite3.OperationalError:
        pass

    conn.commit()
    conn.close()

def create_streak_table():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS streaks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        current_streak INTEGER DEFAULT 0,
        longest_streak INTEGER DEFAULT 0,
        last_login_date TEXT,
        freeze_count INTEGER DEFAULT 1
    )
    """)

    conn.commit()
    conn.close()

def create_achievements_table():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS achievements (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        badge_name TEXT,
        earned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def create_database():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        email TEXT,
        target TEXT
    )
    """)

    # Progress Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS progress (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        total_tests INTEGER DEFAULT 0,
        total_questions INTEGER DEFAULT 0,
        correct_answers INTEGER DEFAULT 0,
        score INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()

    # Call helpers
    create_achievements_table()
    create_streak_table()
    add_freeze_column()
    create_learning_analysis_table()
    create_revision_table()
    create_notification_table()
    print("✅ Database, Achievements, Streaks, Learning Analysis, Revision & Notification Tables setup completed successfully!")

if __name__ == "__main__":
    create_database()