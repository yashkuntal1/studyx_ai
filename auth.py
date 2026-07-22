import sqlite3
current_user = None

def signup():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    print("\n===== STUDYX AI SIGNUP =====")

    name = input("Enter Name: ")
    email = input("Enter Email: ")
    password = input("Enter Password: ")
    target_exam = input("Target Exam (SSC/UPSC/JEE/NEET etc.): ")

    try:
        cursor.execute("""
        INSERT INTO users(name, email, password, target_exam)
        VALUES (?, ?, ?, ?)
        """, (name, email, password, target_exam))

        conn.commit()
        print("\n✅ Account Created Successfully!")

    except sqlite3.IntegrityError:
        print("\n❌ This email is already registered.")

    conn.close()
def login():
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    print("\n===== STUDYX AI LOGIN =====")

    email = input("Enter Email: ")
    password = input("Enter Password: ")

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cursor.fetchone()

    if user:
     global current_user
     current_user = user
     print(f"\n✅ Welcome {user[1]}!")
    else:
     print("\n❌ Invalid Email or Password!")

    conn.close()

def get_current_user():
    return current_user
def view_profile():
    global current_user
    if not current_user:
        print("\n❌ Please login first!")
        return

    print("\n==============================")
    print("👤 USER PROFILE")
    print("==============================")
    print(f"Name:        {current_user[1]}")
    print(f"Email:       {current_user[2]}")
    print(f"Target Exam: {current_user[4]}")
    print("==============================")

def update_profile():
    global current_user
    if not current_user:
        print("\n❌ Please login first!")
        return

    print("\n==============================")
    print("⚙️ UPDATE PROFILE")
    print("==============================")
    print("1. Update Name")
    print("2. Update Target Exam")
    print("3. Update Password")
    print("4. Back")
    
    choice = input("Select option: ")
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    if choice == "1":
        new_name = input("Enter New Name: ").strip()
        cursor.execute("UPDATE users SET name=? WHERE id=?", (new_name, current_user[0]))
        conn.commit()
        print("✅ Name updated successfully!")
    elif choice == "2":
        print("\nSelect New Target Exam:")
        print("1. SSC  2. UPSC  3. JEE  4. NEET  5. General")
        exam_choice = input("Select option (1-5): ")
        exam_modes = {"1": "SSC", "2": "UPSC", "3": "JEE", "4": "NEET"}
        new_exam = exam_modes.get(exam_choice, "General")
        
        cursor.execute("UPDATE users SET target_exam=? WHERE id=?", (new_exam, current_user[0]))
        conn.commit()
        print(f"✅ Target Exam updated to {new_exam}!")
    elif choice == "3":
        new_pass = input("Enter New Password: ").strip()
        cursor.execute("UPDATE users SET password=? WHERE id=?", (new_pass, current_user[0]))
        conn.commit()
        print("✅ Password updated successfully!")

    # Refresh current_user session
    cursor.execute("SELECT * FROM users WHERE id=?", (current_user[0],))
    current_user = cursor.fetchone()
    conn.close()

def forgot_password():
    print("\n==============================")
    print("🔑 FORGOT PASSWORD RECOVERY")
    print("==============================")
    
    email = input("Enter your registered Email: ").strip().lower()
    
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM users WHERE email=?", (email,))
    user = cursor.fetchone()
    
    if user:
        print(f"\nAccount found for {user[1]}!")
        new_pass = input("Enter your NEW Password: ").strip()
        cursor.execute("UPDATE users SET password=? WHERE email=?", (new_pass, email))
        conn.commit()
        print("✅ Password updated successfully! Ab aap naye password se login kar sakte hain.")
    else:
        print("\n❌ Error: Yeh email registered nahi hai!")
        
    conn.close()
    def show_dashboard():
     global current_user
    if not current_user:
        print("\n❌ Please login first!")
        return

    user_id = current_user[0]
    user_name = current_user[1]
    target_exam = current_user[4]

    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()

    # User progress data fetch karna
    cursor.execute("SELECT score, total_questions FROM user_progress WHERE user_id=?", (user_id,))
    records = cursor.fetchall()
    conn.close()

    total_tests = len(records)
    total_score = sum([r[0] for r in records])
    total_ques = sum([r[1] for r in records])

    accuracy = (total_score / total_ques * 100) if total_ques > 0 else 0

    print("\n==============================")
    print(f"📊 LEARNING DASHBOARD - {user_name.upper()}")
    print("==============================")
    print(f"🎯 Target Exam : {target_exam}")
    print(f"📝 Tests Given : {total_tests}")
    print(f"🎯 Total Score : {total_score} / {total_ques}")
    print(f"⚡ Accuracy    : {accuracy:.1f}%")
    print("------------------------------")
    
    # Step 10.12: AI Recommendation Logic
    print("🤖 AI PERSONAL RECOMMENDATION:")
    if total_tests == 0:
        print("💡 Tip: Aapne abhi koi test nahi diya hai. Pehle 'Quiz' ya 'Test Series' attempt karein!")
    elif accuracy < 50:
        print("💡 Tip: Aapka score weak hai. Basic concepts aur revise karne ki zaroorat hai.")
    elif accuracy < 80:
        print("💡 Tip: Performance acchi hai! Speed aur accuracy par thoda aur dhyan dein.")
    else:
        print("💡 Tip: Outstanding Performance! Aap exam ke liye ekdum ready hain.")
    print("==============================\n")


def show_dashboard():
    global current_user
    if not current_user:
        print('\n? Please login first!')
        return
    user_id = current_user[0]
    user_name = current_user[1]
    target_exam = current_user[4]
    conn = sqlite3.connect('studyx_ai.db')
    cursor = conn.cursor()
    cursor.execute('SELECT score, total_questions FROM user_progress WHERE user_id=?', (user_id,))
    records = cursor.fetchall()
    conn.close()
    total_tests = len(records)
    total_score = sum([r[0] for r in records])
    total_ques = sum([r[1] for r in records])
    accuracy = (total_score / total_ques * 100) if total_ques > 0 else 0
    print('\n==============================')
    print(f'?? LEARNING DASHBOARD - {user_name.upper()}')
    print('==============================')
    print(f'?? Target Exam : {target_exam}')
    print(f'?? Tests Given : {total_tests}')
    print(f'?? Total Score : {total_score} / {total_ques}')
    print(f'? Accuracy    : {accuracy:.1f}%')
    print('------------------------------')
    print('?? AI PERSONAL RECOMMENDATION:')
    if total_tests == 0:
        print('?? Tip: Aapne abhi koi test nahi diya hai. Pehle Quiz ya Test Series attempt karein!')
    elif accuracy < 50:
        print('?? Tip: Aapka score weak hai. Basic concepts aur revise karne ki zaroorat hai.')
    elif accuracy < 80:
        print('?? Tip: Performance acchi hai! Speed aur accuracy par thoda aur dhyan dein.')
    else:
        print('?? Tip: Outstanding Performance! Aap exam ke liye ekdum ready hain.')
    print('==============================\n')
