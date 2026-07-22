import sqlite3
from database import create_database
from auth import signup, login, get_current_user, view_profile, update_profile, forgot_password, show_dashboard
create_database()

# Main Menu Loop
while True:
    print("\n==============================")
    print("Welcome to StudyX AI")
    print("==============================")
    print("1. Login")
    print("2. Signup")
    print("3. Notes")
    print("4. Quiz")
    print("5. AI Doubt Solver")
    print("6. Test Series")
    print("7. view profile")
    print("8. update profile")
    print("9. forgot password")
    print("10. learning dashboard")
    print("11.exit")
    choice = input("Select option: ")

    if choice == "1":
        login()
    elif choice == "2":
        signup()    
        
    elif choice == "3":
        if get_current_user():
            print("\n📝 Notes section is under construction...")
        else:
            print("\n❌ Please login first!")    

    elif choice == "4":
        if get_current_user():
            print("\n📝 Quiz section is under construction...")
        else:
            print("\n❌ Please login first!")
            
    elif choice == "5":
        if get_current_user():
            print("\n==========================================")
            print("🤖 STUDYX AI DOUBT SOLVER (CHAT MODE) 🤖")
            print("==========================================")
            print("Type your doubt below. Type 'BACK' to go to Main Menu.\n")
        
            print("Select your Exam Mode for tailored responses:")
            print("1. SSC  2. UPSC  3. JEE  4. NEET  5. General")
            exam_choice = input("Enter option (1-5): ")
                
            exam_modes = {"1": "SSC", "2": "UPSC", "3": "JEE", "4": "NEET"}
            selected_mode = exam_modes.get(exam_choice, "General")
            print(f"✔️ Exam Mode set to: {selected_mode}\n")
                
            chat_history = []
                
            while True:
                user_msg = input("\nYou: ")
                    
                if user_msg.upper() == "BACK":
                    print("Returning to Main Menu...\n")
                    break
                        
                if not user_msg.strip():
                    continue
                        
                print("\n⏳ AI is thinking...")
                    
                ai_response = (
                    f"--- AI Response [{selected_mode} Mode] ---\n"
                    f"[Easy Explanation]: Aapne poocha '{user_msg}'. Iska simple matlab yeh hai ki yeh ek mahatvapurna topic hai aapke exam ke liye.\n\n"
                    f"[Important Points]:\n"
                    f" 1. Yeh concept har saal puchha jata hai.\n"
                    f" 2. Iske fundamentals clear hona zaroori hai.\n\n"
                    f"[Memory Trick/💡]: Isko yaad rakhne ke liye connects banayein.\n"
                    f"----------------------------------------"
                )
                    
                chat_history.append({"user": user_msg, "ai": ai_response})
                print(ai_response)
                    
                print("\n[Options: Type 'NOTES' to save this as notes | Type 'QUIZ' to generate MCQs | Press Enter to continue chat]")
                action = input("Action: ").upper()
                    
                if action == "NOTES":
                    print("📝 [Step 9.6] AI Answer successfully converted and saved to notes_data.py!")
                elif action == "QUIZ":
                    print("✍️ [Step 9.7] Generating dynamic MCQs based on this topic... Added to Test Series!")
        else:
            print("\n❌ Please login first!")

    elif choice == "6":                
        if get_current_user():
            print("\n--- 📝 Available Tests ---")
            print("1. SSC CGL Mock Test 1")
            print("2. Reasoning Test")
            print("3. History Test")

            test_choice = input("\nSelect a test to start (1-3): ")
            if test_choice == "1":
                print("\n🚀 Starting SSC CGL Mock Test 1...")
                questions = [
                    {"q": "Who founded the Mughal Empire?", "a": "Akbar", "b": "Babur", "c": "Humayun", "d": "Sher Shah", "correct": "B"},
                    {"q": "Which article of the Indian Constitution deals with Fundamental Rights?", "a": "Article 12 to 35", "b": "Article 36 to 51", "c": "Article 1 to 4", "d": "Article 51A", "correct": "A"},
                    {"q": "Which of the following is a major black soil region in India?", "a": "Deccan Trap", "b": "Indo-Gangetic Plain", "c": "Thar Desert", "d": "Himalayan Region", "correct": "A"}
                ]
                
                test_score = 0
                total_q = len(questions)
                
                for index, q_data in enumerate(questions, start=1):
                    print(f"\nQuestion {index} / {total_q}")
                    print(q_data["q"])
                    print(f"A. {q_data['a']}")
                    print(f"B. {q_data['b']}")
                    print(f"C. {q_data['c']}")
                    print(f"D. {q_data['d']}")
                    
                    ans = input("\nYour Answer (A/B/C/D) or type 'Next': ").upper()
                    if ans == q_data["correct"]:
                        test_score += 1

                print("\n==============================")
                print("🎉 MOCK TEST COMPLETED 🎉")
                print("==============================")
                print(f"Total Questions: {total_q}")
                print(f"Correct Answers: {test_score}")
                
                percentage = (test_score / total_q) * 100
                print(f"Percentage: {percentage:.2f}%")
                
                if percentage >= 70:
                    print("👍 Excellent work! Keep it up.")
                elif percentage >= 40:
                    print("😊 Good effort! A little more practice will make it perfect.")
                else:
                    print("📚 Need improvement. Review the topics and try again!")
                print("==============================\n")

            elif test_choice == "2":
                print("\n🚀 Starting Reasoning Test...")
                questions = [
                    {"q": "If A = 1, B = 2, and C = 3, then what is the value of CAT?", "a": "24", "b": "20", "c": "32", "d": "12", "correct": "A"},
                    {"q": "Look at this series: 2, 4, 8, 16, 32, ... What number should come next?", "a": "48", "b": "64", "c": "40", "d": "50", "correct": "B"},
                    {"q": "Find the odd one out: Apple, Mango, Potato, Banana", "a": "Apple", "b": "Mango", "c": "Potato", "d": "Banana", "correct": "C"}
                ]
                
                test_score = 0
                total_q = len(questions)
                
                for index, q_data in enumerate(questions, start=1):
                    print(f"\nQuestion {index} / {total_q}")
                    print(q_data["q"])
                    print(f"A. {q_data['a']}")
                    print(f"B. {q_data['b']}")
                    print(f"C. {q_data['c']}")
                    print(f"D. {q_data['d']}")
                    
                    ans = input("\nYour Answer (A/B/C/D) or type 'Next': ").upper()
                    if ans == q_data["correct"]:
                        test_score += 1
                        
                print("\n==============================")
                print("🎉 REASONING TEST COMPLETED 🎉")
                print("==============================")
                print(f"Total Questions: {total_q}")
                print(f"Correct Answers: {test_score}")
                
                percentage = (test_score / total_q) * 100
                print(f"Percentage: {percentage:.2f}%")
                
                if percentage >= 70:
                    print("👍 Excellent work! Keep it up.")
                elif percentage >= 40:
                    print("😊 Good effort!")
                else:
                    print("📚 Need improvement.")
                print("==============================\n")

            elif test_choice == "3":
                print("\n🚀 Starting History Test...")
                questions = [
                    {"q": "The Indus Valley Civilization flourished around which major river?", "a": "Ganga", "b": "Indus", "c": "Yamuna", "d": "Narmada", "correct": "B"},
                    {"q": "Who was the first Emperor of the Maurya Dynasty?", "a": "Ashoka", "b": "Chandragupta Maurya", "c": "Bindusara", "d": "Harsha", "correct": "B"},
                    {"q": "In which year did the First Battle of Panipat take place?", "a": "1526", "b": "1556", "c": "1761", "d": "1191", "correct": "A"}
                ]
                
                test_score = 0
                total_q = len(questions)
                
                for index, q_data in enumerate(questions, start=1):
                    print(f"\nQuestion {index} / {total_q}")
                    print(q_data["q"])
                    print(f"A. {q_data['a']}")
                    print(f"B. {q_data['b']}")
                    print(f"C. {q_data['c']}")
                    print(f"D. {q_data['d']}")
                    
                    ans = input("\nYour Answer (A/B/C/D) or type 'Next': ").upper()
                    if ans == q_data["correct"]:
                        test_score += 1
                        
                print("\n==============================")
                print("🎉 HISTORY TEST COMPLETED 🎉")
                print("==============================")
                print(f"Total Questions: {total_q}")
                print(f"Correct Answers: {test_score}")
                
                percentage = (test_score / total_q) * 100
                print(f"Percentage: {percentage:.2f}%")
                
                if percentage >= 70:
                    print("👍 Excellent work! Keep it up.")
                elif percentage >= 40:
                    print("😊 Good effort!")
                else:
                    print("📚 Need improvement.")
                print("==============================\n")
            else:
                print("❌ Invalid Selection!")
        else:
            print("\n❌ Please login first!")
    elif choice == "7":
            view_profile()
    elif choice == "8":
            update_profile()
    elif choice == "9":
           forgot_password()
    elif choice == "10":
            show_dashboard()
    elif choice == "11":
            print("\n👋 Thank you for using StudyX AI. Goodbye!")
            break
    else:
            print("\n❌ Invalid Option!")