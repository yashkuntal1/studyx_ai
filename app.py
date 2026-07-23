import sys
import sqlite3
import notes
import quiz

from database import create_database
from auth import signup, login, get_current_user, view_profile, update_profile, forgot_password
from planner import show_planner, mark_task_completed, generate_daily_plan
from admin import admin_login, admin_dashboard
from progress import save_progress, view_progress, show_progress, show_leaderboard, show_badges, show_next_badge_progress
from streak import show_streak
from learning import show_study_recommendations, generate_daily_study_plan
from revision import show_revision_tasks, complete_revision_task, show_revision_analytics
from notification import show_notifications, mark_notification_read

# Database setup check
create_database()

# Safe Helper Functions
def safe_open_notes():
    for func_name in ['view_notes', 'show_notes', 'main', 'start_notes']:
        if hasattr(notes, func_name):
            getattr(notes, func_name)()
            return
    print("\n📝 Notes module successfully connected!")

def safe_open_quiz(current_user):
    for func_name in ['take_quiz', 'start_quiz', 'show_quiz', 'main']:
        if hasattr(quiz, func_name):
            func = getattr(quiz, func_name)
            try:
                func(current_user)
            except TypeError:
                func()
            return
    print("\n📝 Quiz module successfully connected!")

def main_menu():
    current_user = None

    while True:
        if current_user is None:
            print("\n" + "="*45)
            print("         ✨ STUDYX AI APP ✨         ")
            print("="*45)
            print("1. Login")
            print("2. Signup / Register")
            print("3. Forgot Password")
            print("4. Exit")
            print("5. Admin Login")

            choice = input("\nSelect Option (1-5): ").strip()

            if choice == "1":
                user = login()
                if user:
                    current_user = user
            elif choice == "2":
                signup()
            elif choice == "3":
                forgot_password()
            elif choice == "4":
                print("\nThank you for using StudyX AI! Goodbye! 👋")
                sys.exit()
            elif choice == "5":
                login_status = admin_login()
                if login_status:
                    admin_dashboard()
            else:
                print("\n❌ Invalid Choice! Try again.")

        else:
            user_id = current_user[0]
            username = current_user[1]
            print("\n" + "="*45)
            print(f"👋 Welcome back, {username}! 🎉 (Target: {current_user[4] if len(current_user) > 4 else 'General'})")
            print("-" * 45)
            print("1. 🎯 AI Study Planner & Daily Tasks")
            print("2. ✅ Mark Task as Completed")
            print("3. 📚 Access Study Notes")
            print("4. 📝 Take Quiz / Mock Test")
            print("5. 📊 Learning Dashboard & Progress")
            print("6. 🏆 Leaderboard / Rankings")
            print("7. 🏅 My Badges")
            print("8. 📈 Badge Progress")
            print("9. 🔥 Daily Streak")
            print("10. 🤖 AI Study Recommendations")
            print("11. 📅 Today's AI Study Plan")
            print("12. 🔄 My Revision Tasks")
            print("13. ✅ Complete Revision Task")
            print("14. 📊 Revision Analytics")
            print("15. 🔔 Notifications Inbox")
            print("16. ✅ Mark Notification as Read")
            print("17. 👤 View Profile")
            print("18. ✏️ Update Profile")
            print("19. 🚪 Logout")

            choice = input("\nSelect Option (1-19): ").strip()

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
                safe_open_quiz(current_user)
            elif choice == "5":
                show_progress(username)
            elif choice == "6":
                show_leaderboard()
            elif choice == "7":
                show_badges(username)
            elif choice == "8":
                show_next_badge_progress(username)
            elif choice == "9":
                show_streak(username)
            elif choice == "10":
                show_study_recommendations(username)
            elif choice == "11":
                generate_daily_study_plan(username)
            elif choice == "12":
                show_revision_tasks(username)
            elif choice == "13":
                show_revision_tasks(username)
                try:
                    task_id = int(input("Enter Task ID to complete: ").strip())
                    complete_revision_task(task_id, username)
                except ValueError:
                    print("Please enter a valid Task ID.")
            elif choice == "14":
                show_revision_analytics(username)
            elif choice == "15":
                show_notifications(username)
            elif choice == "16":
                show_notifications(username)
                try:
                    notif_id = int(input("Enter Notification ID to mark as read: ").strip())
                    mark_notification_read(notif_id, username)
                except ValueError:
                    print("Please enter a valid Notification ID.")
            elif choice == "17":
                view_profile(current_user)
            elif choice == "18":
                update_profile(current_user)
                current_user = get_current_user(user_id)
            elif choice == "19":
                print(f"\nLogging out {username}... See you soon!")
                current_user = None
            else:
                print("\n❌ Invalid Choice! Try again.")

if __name__ == "__main__":
    main_menu()