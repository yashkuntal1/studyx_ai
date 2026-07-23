import sqlite3
import hashlib
from streak import update_streak
from notification import generate_notifications

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def signup():
    print("\n" + "="*45)
    print("             📝 USER SIGNUP 📝              ")
    print("="*45)
    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()
    email = input("Enter Email: ").strip()
    target = input("Enter Target Exam (e.g. SSC, UPSC, JEE): ").strip()

    if not username or not password:
        print("\n❌ Username and Password cannot be empty!")
        return

    hashed_pw = hash_password(password)

    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO users (username, password, email, target)
        VALUES (?, ?, ?, ?)
        """, (username, hashed_pw, email, target))

        # Create initial progress record
        cursor.execute("""
        INSERT INTO progress (username, total_tests, total_questions, correct_answers, score)
        VALUES (?, 0, 0, 0, 0)
        """, (username,))

        conn.commit()
        print("\n✅ Registration Successful! You can now login.")
    except sqlite3.IntegrityError:
        print("\n❌ Username already exists! Try a different one.")
    finally:
        conn.close()

def login():
    print("\n" + "="*45)
    print("              🔑 USER LOGIN 🔑              ")
    print("="*45)
    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    hashed_pw = hash_password(password)

    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, username, password, email, target
    FROM users
    WHERE username = ? AND password = ?
    """, (username, hashed_pw))

    user = cursor.fetchone()
    conn.close()

    if user:
        username = user[1]
        print(f"\n🎉 Welcome back, {username}!")

        # Automatic Streak & Notification Updates
        update_streak(username)
        generate_notifications(username)

        return user
    else:
        print("\n❌ Invalid Username or Password!")
        return None

def get_current_user(user_id):
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, username, password, email, target
    FROM users
    WHERE id = ?
    """, (user_id,))

    user = cursor.fetchone()
    conn.close()
    return user

def view_profile(current_user):
    if not current_user:
        print("\n❌ No user profile found.")
        return

    print("\n========== 👤 User Profile ==========")
    print(f"User ID  : {current_user[0]}")
    print(f"Username : {current_user[1]}")
    print(f"Email    : {current_user[3] if current_user[3] else 'Not provided'}")
    print(f"Target   : {current_user[4] if len(current_user) > 4 else 'General'}")
    print("=====================================\n")

def update_profile(current_user):
    if not current_user:
        print("\n❌ Login required to update profile.")
        return

    user_id = current_user[0]

    print("\n========== ✏️ Update Profile ==========")
    new_email = input("Enter New Email (press Enter to keep current): ").strip()
    new_target = input("Enter New Target Exam (press Enter to keep current): ").strip()

    email = new_email if new_email else current_user[3]
    target = new_target if new_target else (current_user[4] if len(current_user) > 4 else 'General')

    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE users
    SET email = ?, target = ?
    WHERE id = ?
    """, (email, target, user_id))

    conn.commit()
    conn.close()

    print("\n✅ Profile updated successfully!")

def forgot_password():
    print("\n========== 🔑 Forgot Password ==========")
    username = input("Enter Username: ").strip()
    email = input("Enter Registered Email: ").strip()

    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id FROM users WHERE username = ? AND email = ?
    """, (username, email))

    user = cursor.fetchone()

    if user:
        new_password = input("Enter New Password: ").strip()
        if new_password:
            hashed_pw = hash_password(new_password)
            cursor.execute("""
            UPDATE users SET password = ? WHERE id = ?
            """, (hashed_pw, user[0]))
            conn.commit()
            print("\n✅ Password reset successfully! You can login now.")
        else:
            print("\n❌ Password cannot be empty!")
    else:
        print("\n❌ Details mismatched or User not found!")

    conn.close()