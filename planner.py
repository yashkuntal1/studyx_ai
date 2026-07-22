import sqlite3
from datetime import datetime, timedelta

def get_db():
    return sqlite3.connect("studyx_ai.db")

# Step 11.2 - Generate Daily Study Plan
def generate_daily_plan(user_id):
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT target_exam FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    exam = user[0] if user and user[0] else "SSC CGL"
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    cursor.execute("SELECT COUNT(*) FROM study_plan WHERE user_id = ? AND date = ?", (user_id, today))
    if cursor.fetchone()[0] > 0:
        conn.close()
        return

    sample_plans = [
        ("Maths / Quant", "Practice 20 Algebra & Geometry Questions", "1.5 Hours"),
        ("Reasoning", "Solve 2 Mock Tests & Analyze Weak Areas", "1 Hour"),
        ("General Awareness", "Revise Indian Constitution & Polity Notes", "1 Hour"),
        ("English", "Practice Reading Comprehension & Synonyms", "45 Mins")
    ]
    
    for subject, task, duration in sample_plans:
        cursor.execute('''
            INSERT INTO study_plan (user_id, date, subject, task, duration)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, today, subject, task, duration))
        
    conn.commit()
    conn.close()

# Step 11.3, 11.4, 11.5, 11.6 & 11.7 - Master Planner View
def show_planner(user_id):
    conn = get_db()
    cursor = conn.cursor()
    today = datetime.now().strftime("%Y-%m-%d")
    
    print("\n" + "="*55)
    print(f"📌 YOUR AI STUDY PLANNER & COACH ({today})")
    print("="*55)
    
    # 1. Streak Display (Step 11.5)
    cursor.execute("SELECT current_streak FROM user_streaks WHERE user_id = ?", (user_id,))
    streak = cursor.fetchone()
    current_streak = streak[0] if streak else 0
    print(f"🔥 Daily Streak: {current_streak} Days Active!")
    print("-" * 55)

    # 2. Fetch Tasks
    cursor.execute("SELECT id, subject, task, duration, status FROM study_plan WHERE user_id = ? AND date = ?", (user_id, today))
    tasks = cursor.fetchall()
    
    if not tasks:
        generate_daily_plan(user_id)
        cursor.execute("SELECT id, subject, task, duration, status FROM study_plan WHERE user_id = ? AND date = ?", (user_id, today))
        tasks = cursor.fetchall()

    for t in tasks:
        status_icon = "✅" if t[4] == "Completed" else "❌"
        print(f"[{t[0]}] {status_icon} {t[1]} - {t[2]} ({t[3]}) - [{t[4]}]")
        
    print("-" * 55)
    
    # Step 11.6 & 11.7 - Smart AI Recommendations & Revision Planner
    get_ai_recommendations(user_id, tasks)
    
    print("="*55)
    conn.close()

# Step 11.6 & 11.7 Logic
def get_ai_recommendations(user_id, tasks):
    print("\n🤖 SMART AI COACH RECOMMENDATIONS:")
    completed_count = sum(1 for t in tasks if t[4] == "Completed")
    total_tasks = len(tasks)
    
    if completed_count == 0:
        print("💡 Alert: Aaj abhi tak koi task complete nahi hua. Quant se shuruat karo!")
    elif completed_count < total_tasks:
        print(f"💡 Progress: {completed_count}/{total_tasks} tasks done. Baaki pending tasks jaldi niptao!")
    else:
        print("🎉 Awesome! Aaj ke saare targets poore ho gaye. Weak topics ka Revision kar lo!")

    # Revision Planner Suggestion (Step 11.6)
    print("🔄 Revision Suggestion: Indian Constitution & Polity notes ko 15 mins revise karo.")

# Step 11.3 - Mark Task as Completed
def mark_task_completed(user_id, task_id):
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("UPDATE study_plan SET status = 'Completed' WHERE id = ? AND user_id = ?", (task_id, user_id))
    
    if cursor.rowcount > 0:
        print("\n🎉 Task Completed Mark Ho Gaya!")
        update_user_streak(user_id)
    else:
        print("\n❌ Invalid Task ID!")
        
    conn.commit()
    conn.close()

# Step 11.4 & 11.5 - Auto Progress & Streak Logic
def update_user_streak(user_id):
    conn = get_db()
    cursor = conn.cursor()
    
    today = datetime.now().strftime("%Y-%m-%d")
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    
    cursor.execute("SELECT current_streak, last_study_date FROM user_streaks WHERE user_id = ?", (user_id,))
    streak_data = cursor.fetchone()
    
    if not streak_data:
        cursor.execute("INSERT INTO user_streaks (user_id, current_streak, last_study_date) VALUES (?, 1, ?)", (user_id, today))
        print("🔥 Streak Started: 1 Day!")
    else:
        current_streak, last_date = streak_data
        if last_date == today:
            pass
        elif last_date == yesterday:
            new_streak = current_streak + 1
            cursor.execute("UPDATE user_streaks SET current_streak = ?, last_study_date = ? WHERE user_id = ?", (new_streak, today, user_id))
            print(f"🔥 Daily Streak Maintained! Current Streak: {new_streak} Days!")
        else:
            cursor.execute("UPDATE user_streaks SET current_streak = 1, last_study_date = ? WHERE user_id = ?", (today, user_id))
            print("🔥 New Streak Started: 1 Day!")
            
    conn.commit()
    conn.close()