import sqlite3

def get_db():
    return sqlite3.connect("studyx_ai.db")

def get_current_user(user_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

def login():
    print("\n====== STUDYX AI LOGIN ======")
    email = input("Enter Email: ").strip()
    password = input("Enter Password: ").strip()

    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM users WHERE email = ? AND password = ?", (email, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        print(f"\n✅ Welcome {user[1]}!")
        return user
    else:
        print("\n❌ Invalid Email or Password!")
        return None

def signup():
    print("\n====== STUDYX AI SIGNUP ======")
    username = input("Enter Username: ").strip()
    email = input("Enter Email: ").strip()
    password = input("Enter Password: ").strip()
    target_exam = input("Enter Target Exam (e.g. SSC CGL): ").strip()

    conn = get_db()
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO users (username, email, password, target_exam) VALUES (?, ?, ?, ?)",
                       (username, email, password, target_exam))
        conn.commit()
        print("\n✅ Registration Successful! Ab login kar sakte hain.")
    except sqlite3.IntegrityError:
        print("\n❌ Email ya Username pehle se registered hai!")
    finally:
        conn.close()

def forgot_password():
    print("\n====== FORGOT PASSWORD ======")
    email = input("Enter your registered Email: ").strip()
    new_pass = input("Enter NEW Password: ").strip()

    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("UPDATE users SET password = ? WHERE email = ?", (new_pass, email))
    conn.commit()

    if cursor.rowcount > 0:
        print("\n✅ Password updated successfully!")
    else:
        print("\n❌ Error: Yeh email registered nahi hai!")
        
    conn.close()

def show_dashboard(user):
    print("\n" + "="*40)
    print(f"📊 LEARNING DASHBOARD - {user[1].upper()}")
    print("="*40)
    print(f"👤 Username: {user[1]}")
    print(f"📧 Email: {user[2]}")
    print(f"🎯 Target Exam: {user[4] if len(user) > 4 else 'SSC CGL'}")
    print("="*40)

def view_profile(user):
    show_dashboard(user)

def update_profile(user):
    print("\n====== UPDATE PROFILE ======")
    new_exam = input("Enter New Target Exam: ").strip()
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET target_exam = ? WHERE id = ?", (new_exam, user[0]))
    conn.commit()
    conn.close()
    print("✅ Target Exam updated successfully!")