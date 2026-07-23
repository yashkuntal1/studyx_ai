import sqlite3
from revision import generate_revision_tasks

def update_learning_analysis(username, subject, total_questions, correct_answers):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT total_attempted, correct_answers
    FROM learning_analysis
    WHERE username = ? AND subject = ?
    """, (username, subject))

    data = cursor.fetchone()

    if data:
        attempted = data[0] + total_questions
        correct = data[1] + correct_answers
        accuracy = (correct / attempted) * 100 if attempted > 0 else 0

        cursor.execute("""
        UPDATE learning_analysis
        SET total_attempted = ?,
            correct_answers = ?,
            accuracy = ?
        WHERE username = ? AND subject = ?
        """, (attempted, correct, accuracy, username, subject))
    else:
        accuracy = (correct_answers / total_questions) * 100 if total_questions > 0 else 0

        cursor.execute("""
        INSERT INTO learning_analysis (username, subject, total_attempted, correct_answers, accuracy)
        VALUES (?, ?, ?, ?, ?)
        """, (username, subject, total_questions, correct_answers, accuracy))

    conn.commit()
    conn.close()

def show_study_recommendations(username):
    # Auto-generate pending revision tasks for weak subjects
    generate_revision_tasks(username)

    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT subject, accuracy
    FROM learning_analysis
    WHERE username = ?
    ORDER BY accuracy ASC
    """, (username,))

    subjects = cursor.fetchall()
    conn.close()

    print("\n====== AI Study Recommendations ======")

    if not subjects:
        print("No learning data available yet. Complete a quiz first!")
        print("======================================\n")
        return

    for subject, accuracy in subjects:
        if accuracy < 50:
            print(f"🔴 {subject}: Revise immediately! (Accuracy: {round(accuracy, 1)}%)")
        elif accuracy < 70:
            print(f"🟡 {subject}: Practice more questions. (Accuracy: {round(accuracy, 1)}%)")
        else:
            print(f"🟢 {subject}: Good progress! Continue practice. (Accuracy: {round(accuracy, 1)}%)")

    print("======================================\n")

def generate_daily_study_plan(username):
    # Auto-generate pending revision tasks
    generate_revision_tasks(username)

    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT subject, accuracy
    FROM learning_analysis
    WHERE username = ?
    ORDER BY accuracy ASC
    LIMIT 3
    """, (username,))

    weak_subjects = cursor.fetchall()
    conn.close()

    print("\n========== Today's AI Study Plan ==========")

    if not weak_subjects:
        print("No learning data available. Take quizzes to generate a personalized study plan!")
        print("===========================================\n")
        return

    for i, (subject, accuracy) in enumerate(weak_subjects, 1):
        if accuracy < 50:
            task = "Revise theory + Solve 30 questions"
        elif accuracy < 70:
            task = "Practice 20 questions"
        else:
            task = "Quick revision + 10 questions"

        print(f"{i}. {subject}")
        print(f"   Accuracy   : {round(accuracy, 1)}%")
        print(f"   Today's Task: {task}\n")

    print("===========================================\n")