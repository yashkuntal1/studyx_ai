import sqlite3

def unlock_badge(username, badge_name):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM achievements
    WHERE username = ? AND badge_name = ?
    """, (username, badge_name))

    badge = cursor.fetchone()

    if not badge:
        cursor.execute("""
        INSERT INTO achievements (username, badge_name)
        VALUES (?, ?)
        """, (username, badge_name))

        conn.commit()
        print(f"\n🥇 Congratulations! Badge Unlocked: {badge_name}")

    conn.close()

def check_achievements(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT total_tests, correct_answers, score
    FROM progress
    WHERE username = ?
    """, (username,))

    data = cursor.fetchone()
    conn.close()

    if not data:
        return

    total_tests, correct_answers, score = data
    total_tests = total_tests or 0
    correct_answers = correct_answers or 0
    score = score or 0

    # Quiz/Test Milestones
    if total_tests >= 1:
        unlock_badge(username, "First Step")

    if total_tests >= 10:
        unlock_badge(username, "Quiz Explorer")

    if total_tests >= 50:
        unlock_badge(username, "Quiz Master")

    # Correct Answer Milestones
    if correct_answers >= 100:
        unlock_badge(username, "Century Solver")

    if correct_answers >= 500:
        unlock_badge(username, "Knowledge Champion")

    # Score Milestones
    if score >= 1000:
        unlock_badge(username, "Top Scorer")

def show_next_badge_progress(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT total_tests, correct_answers, score
    FROM progress
    WHERE username = ?
    """, (username,))

    data = cursor.fetchone()
    conn.close()

    if not data:
        print("\nNo progress available.")
        return

    total_tests, correct_answers, score = data
    total_tests = total_tests or 0
    correct_answers = correct_answers or 0
    score = score or 0

    print("\n====== Next Badge Progress ======")

    # Test milestones progress
    if total_tests < 10:
        print(f"Quiz Explorer   : {total_tests}/10 Tests")
    elif total_tests < 50:
        print(f"Quiz Master     : {total_tests}/50 Tests")

    # Correct Answer milestones progress
    if correct_answers < 100:
        print(f"Century Solver  : {correct_answers}/100 Correct Answers")
    elif correct_answers < 500:
        print(f"Knowledge Champ : {correct_answers}/500 Correct Answers")

    # Score milestones progress
    if score < 1000:
        print(f"Top Scorer      : {score}/1000 Score")

    print("=================================\n")

def update_progress(username, total_questions, correct_answers, score):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM progress WHERE username = ?", (username,))
    user = cursor.fetchone()

    if user:
        cursor.execute("""
        UPDATE progress
        SET total_tests = total_tests + 1,
            total_questions = total_questions + ?,
            correct_answers = correct_answers + ?,
            score = score + ?
        WHERE username = ?
        """, (total_questions, correct_answers, score, username))
    else:
        cursor.execute("""
        INSERT INTO progress (username, total_tests, total_questions, correct_answers, score)
        VALUES (?, 1, ?, ?, ?)
        """, (username, total_questions, correct_answers, score))

    conn.commit()
    conn.close()

    # Automatically check and trigger all badges
    check_achievements(username)

def save_progress(user_id, activity, score):
    update_progress(str(user_id), 1, 1, score)

def view_progress(user_id):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT username, score, id FROM progress WHERE username = ?
    """, (str(user_id),))

    data = cursor.fetchall()
    conn.close()
    return data

def show_progress(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
        SELECT total_tests, total_questions, correct_answers, score
        FROM progress
        WHERE username = ?
        """, (username,))
        data = cursor.fetchone()
    except sqlite3.OperationalError:
        data = None

    conn.close()

    if data:
        total_tests, total_questions, correct_answers, score = data
        total_tests = total_tests or 0
        total_questions = total_questions or 0
        correct_answers = correct_answers or 0
        score = score or 0

        accuracy = (correct_answers / total_questions * 100) if total_questions > 0 else 0

        print("\n====== StudyX_AI Progress Dashboard ======")
        print("Total Tests          :", total_tests)
        print("Questions Attempted  :", total_questions)
        print("Correct Answers      :", correct_answers)
        print("Total Score          :", score)
        print("Accuracy             :", f"{round(accuracy, 2)}%")
        print("===========================================\n")
    else:
        print("\n====== StudyX_AI Progress Dashboard ======")
        print("Status: Active / Ready")
        print("No test records found yet. Start taking quizzes!")
        print("===========================================\n")

def show_leaderboard():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT username, score, correct_answers 
    FROM progress 
    ORDER BY score DESC 
    LIMIT 10
    """)

    users = cursor.fetchall()
    conn.close()

    print("\n====== StudyX_AI Leaderboard ======")
    if users:
        rank = 1
        for user in users:
            print(f"{rank}. {user[0]} | Score: {user[1]} | Correct: {user[2]}")
            rank += 1
    else:
        print("No users available")
    print("===================================\n")

def show_badges(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT badge_name, earned_at
    FROM achievements
    WHERE username = ?
    ORDER BY earned_at DESC
    """, (username,))

    badges = cursor.fetchall()
    conn.close()

    print("\n====== My Badges ======")
    if badges:
        for i, (badge_name, earned_at) in enumerate(badges, 1):
            print(f"{i}. 🏅 {badge_name} ({earned_at})")
    else:
        print("No badges earned yet.")
    print("=======================\n")