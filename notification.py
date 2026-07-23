import sqlite3

def create_notification(username, message):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO notifications (username, message)
    VALUES (?, ?)
    """, (username, message))

    conn.commit()
    conn.close()

def generate_notifications(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    # Pending Revision Tasks Reminder
    cursor.execute("""
    SELECT COUNT(*)
    FROM revision_tasks
    WHERE username = ? AND status = 'Pending'
    """, (username,))

    pending = cursor.fetchone()[0]

    if pending > 0:
        create_notification(username, f"You have {pending} pending revision tasks!")

    # Streak Reminder
    cursor.execute("""
    SELECT current_streak
    FROM streaks
    WHERE username = ?
    """, (username,))

    streak = cursor.fetchone()

    if streak and streak[0] >= 5:
        create_notification(username, f"🔥 Your {streak[0]} day streak is active! Keep it up!")

    conn.close()

def show_notifications(username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, message, status, created_at
    FROM notifications
    WHERE username = ?
    ORDER BY created_at DESC
    """, (username,))

    notifications = cursor.fetchall()
    conn.close()

    print("\n========== 🔔 Notifications Inbox ==========")

    if not notifications:
        print("No notifications available.\n")
        print("============================================\n")
        return

    for notif in notifications:
        notif_id, message, status, created_at = notif
        status_icon = "🔴 Unread" if status == 'Unread' else "🟢 Read"

        print(f"ID      : {notif_id}")
        print(f"Message : {message}")
        print(f"Status  : {status_icon}")
        print(f"Date    : {created_at}")
        print("-" * 44)

    print("============================================\n")

def mark_notification_read(notification_id, username):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE notifications
    SET status = 'Read'
    WHERE id = ? AND username = ?
    """, (notification_id, username))

    if cursor.rowcount > 0:
        print("\n✅ Notification marked as read!")
    else:
        print("\n❌ Notification not found.")

    conn.commit()
    conn.close()