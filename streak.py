import sqlite3
from datetime import datetime, timedelta
from progress import unlock_badge

def check_streak_rewards(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT current_streak
    FROM streaks
    WHERE username = ?
    """, (username,))

    result = cursor.fetchone()
    conn.close()

    if not result:
        return

    streak = result[0]

    if streak >= 7:
        unlock_badge(username, "7-Day Streak")

    if streak >= 30:
        unlock_badge(username, "30-Day Warrior")

    if streak >= 100:
        unlock_badge(username, "100-Day Legend")

def update_streak(username):
    today = datetime.now().date()
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT current_streak, longest_streak, last_login_date
    FROM streaks
    WHERE username = ?
    """, (username,))

    data = cursor.fetchone()

    if data is None:
        cursor.execute("""
        INSERT INTO streaks (username, current_streak, longest_streak, last_login_date)
        VALUES (?, 1, 1, ?)
        """, (username, str(today)))
    else:
        current, longest, last_login_str = data
        
        if last_login_str:
            last_login = datetime.strptime(last_login_str, "%Y-%m-%d").date()
        else:
            last_login = None

        if today == last_login:
            pass
        elif last_login and today == last_login + timedelta(days=1):
            current += 1
            longest = max(longest, current)
        else:
            current = 1

        cursor.execute("""
        UPDATE streaks
        SET current_streak = ?,
            longest_streak = ?,
            last_login_date = ?
        WHERE username = ?
        """, (current, longest, str(today), username))

    conn.commit()
    conn.close()

    # Automatically check streak milestone rewards
    check_streak_rewards(username)

def show_streak(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT current_streak, longest_streak, last_login_date
    FROM streaks
    WHERE username = ?
    """, (username,))

    data = cursor.fetchone()
    conn.close()

    if data:
        current, longest, last_login = data
        print("\n========= Daily Streak =========")
        print(f"🔥 Current Streak : {current} day(s)")
        print(f"🏆 Longest Streak : {longest} day(s)")
        print(f"📅 Last Login      : {last_login}")
        print("================================")
    else:
        print("\nNo streak data found.\n")