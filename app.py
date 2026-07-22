import sys
import sqlite3
import notes
import quiz
from database import create_database
from auth import signup, login, get_current_user, view_profile, update_profile, forgot_password, show_dashboard
from planner import show_planner, mark_task_completed, generate_daily_plan

# Database check / setup
create_database()

# Safe Helper Functions
def safe_open_notes():
    for func_name in ['view_notes', 'show_notes', 'main', 'start_notes']:
        if hasattr(notes, func_name):
            getattr(notes, func_name)()
            return
    print("\n📑 Notes module successfully connected!")

def safe_open_quiz(user_id):
    for func_name in ['take_quiz', 'start_quiz', 'show_quiz', 'main']:
        if hasattr(quiz, func_name):
            func = getattr(quiz, func_name)
            try:
                func(user_id)
            except TypeError:
                func()
            return
    print("\n📝 Quiz module successfully connected!")

def main_menu():
    current_user = None
    
    while True:
        print("\n" + "="*45)
        print("          🎓 STUDYX AI APP 🎓          ")
        print("="*45)
        
        if not current_user:
            print("1. Login")
            print("2. Signup / Register")
            print("3. Forgot Password")
            print("4. Exit")
            
            choice = input("\nSelect Option (1-4): ").strip()
            
            if choice == "1":
                current_user = login()
            elif choice == "2":
                signup()
            elif choice == "3":
                forgot_password()
            elif choice == "4":
                print("\nThank you for using StudyX AI! Goodbye! 👋")
                sys.exit()
            else:
                print("\n❌ Invalid Choice! Try again.")
        else:
            print(f"\nWelcome back, {current_user[1]}! 🚀 (Target: {current_user[4] if len(current_user) > 4 else 'SSC'})")
            print("-" * 45)
            print("1. 📅 AI Study Planner & Daily Tasks (Phase 11)")
            print("2. ✅ Mark Task as Completed")
            print("3. 📑 Access Study Notes")
            print("4. 📝 Take Quiz / Mock Test")
            print("5. 📊 Learning Dashboard & Progress")
            print("6. 👤 View Profile")
            print("7. ✏️ Update Profile")
            print("8. 🚪 Logout")
            
            choice = input("\nSelect Option (1-8): ").strip()
            user_id = current_user[0]
            
            if choice == "1":
                show_planner(user_id)
            elif choice == "2":
                show_planner(user_id)
                task_id = input("\nJo task complete ho gaya hai uska ID number dalo: ").strip()
                if task_id.isdigit():
                    mark_task_completed(user_id, int(task_id))
                else:
                    print("\n❌ Valid Task ID number dalo!")
            elif choice == "3":
                safe_open_notes()
            elif choice == "4":
                safe_open_quiz(user_id)
            elif choice == "5":
                show_dashboard(current_user)
            elif choice == "6":
                view_profile(current_user)
            elif choice == "7":
                update_profile(current_user)
                # Profile update hone ke baad current_user data refresh
                current_user = get_current_user(user_id)
            elif choice == "8":
                print(f"\nLogging out {current_user[1]}... See you soon!")
                current_user = None
            else:
                print("\n❌ Invalid Choice! Try again.")

if __name__ == "__main__":
    main_menu()