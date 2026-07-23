import sqlite3

def generate_revision_tasks(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT subject, accuracy
    FROM learning_analysis
    WHERE username = ?
    ORDER BY accuracy ASC
    """, (username,))

    subjects = cursor.fetchall()

    for subject, accuracy in subjects:
        if accuracy < 50:
            priority = "High"
        elif accuracy < 70:
            priority = "Medium"
        else:
            continue

        cursor.execute("""
        SELECT id
        FROM revision_tasks
        WHERE username = ? AND subject = ? AND status = 'Pending'
        """, (username, subject))

        exists = cursor.fetchone()

        if not exists:
            cursor.execute("""
            INSERT INTO revision_tasks (username, subject, priority)
            VALUES (?, ?, ?)
            """, (username, subject, priority))

    conn.commit()
    conn.close()

def show_revision_tasks(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, subject, priority, status, created_at
    FROM revision_tasks
    WHERE username = ?
    ORDER BY
        CASE priority
            WHEN 'High' THEN 1
            WHEN 'Medium' THEN 2
            WHEN 'Low' THEN 3
        END,
        created_at DESC
    """, (username,))

    tasks = cursor.fetchall()
    conn.close()

    print("\n========== My Revision Tasks ==========")

    if not tasks:
        print("No revision tasks available.\n")
        print("=======================================\n")
        return

    for task in tasks:
        task_id, subject, priority, status, created_at = task

        print(f"ID       : {task_id}")
        print(f"Subject  : {subject}")
        print(f"Priority : {priority}")
        print(f"Status   : {status}")
        print(f"Created  : {created_at}")
        print("-" * 40)

    print("=======================================\n")

def complete_revision_task(task_id, username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE revision_tasks
    SET status = 'Completed'
    WHERE id = ? AND username = ?
    """, (task_id, username))

    if cursor.rowcount > 0:
        print("\n✅ Revision task marked as completed!")
    else:
        print("\n❌ Task not found.")

    conn.commit()
    conn.close()

def show_revision_analytics(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        COUNT(*) AS total_tasks,
        SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END) AS completed_tasks,
        SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END) AS pending_tasks
    FROM revision_tasks
    WHERE username = ?
    """, (username,))

    result = cursor.fetchone()
    conn.close()

    total = result[0] if result[0] else 0
    completed = result[1] if result[1] else 0
    pending = result[2] if result[2] else 0

    completion_rate = (completed / total * 100) if total > 0 else 0

    print("\n========== Revision Analytics ==========")
    print(f"📚 Total Tasks    : {total}")
    print(f"✅ Completed Tasks: {completed}")
    print(f"⏳ Pending Tasks  : {pending}")
    print(f"📈 Completion Rate: {round(completion_rate, 2)}%")
    print("=======================================\n")